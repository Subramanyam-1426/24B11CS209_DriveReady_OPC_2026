
from typing import Literal, Optional
from typing_extensions import TypedDict

from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, calculate_catering_totals, save_order


# --------------------------------------------------
# PYDANTIC MODEL
# --------------------------------------------------

class CateringOrder(BaseModel):

    name: str = Field(
        description="Customer's full name"
    )

    phone: str = Field(
        description="Customer's contact number"
    )

    event_type: str = Field(
        description="Type of event such as wedding, birthday or corporate event"
    )

    event_date: str = Field(
        description="Date of the catering event"
    )

    guest_count: int = Field(
        description="Total number of guests",
        ge=1
    )

    food_type: Literal[
        "veg",
        "non-veg",
        "mixed"
    ] = Field(
        description="Food preference: veg, non-veg or mixed"
    )

    menu_items: list[str] = Field(
        description="Food items requested by the customer"
    )

    service_type: Literal[
        "buffet",
        "table service",
        "drop-off"
    ] = Field(
        description="Type of catering service"
    )

    venue: str = Field(
        description="Event venue or location"
    )

    notes: Optional[str] = Field(
        default=None,
        description="Additional customer requirements"
    )


# --------------------------------------------------
# SHARED STATE
# --------------------------------------------------

class CateringState(TypedDict, total=False):

    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(CateringOrder)


# --------------------------------------------------
# NODE 1: SALES
# --------------------------------------------------

def sales(state: CateringState) -> dict:

    order = extractor.invoke(
        "Extract the catering booking details from this "
        "customer message. Do not invent customer details. "
        "Use the available information and follow the "
        "specified schema.\n\n"
        + state["message"]
    )

    totals = calculate_catering_totals(
        order.guest_count,
        order.food_type
    )

    return {
        "order": {
            **order.model_dump(),
            "notes": order.notes or "",
            **totals
        }
    }


# --------------------------------------------------
# NODE 2: OWNER APPROVAL
# --------------------------------------------------

def owner_approval(state: CateringState) -> dict:

    decision = interrupt({
        "question": "Approve this catering booking?",
        "order": state["order"]
    })

    return {
        "approved": str(decision).strip().lower()
        in ("yes", "y")
    }


# --------------------------------------------------
# NODE 3: OPERATIONS
# --------------------------------------------------

def operations(state: CateringState) -> dict:

    order = state["order"]

    save_order(order)

    return {
        "reply": (
            f"Your catering booking is confirmed, "
            f"{order['name']}! "
            f"Event: {order['event_type']}. "
            f"Date: {order['event_date']}. "
            f"Guests: {order['guest_count']}. "
            f"Food: {order['food_type']}. "
            f"Service: {order['service_type']}. "
            f"Estimated total: Rs {order['total']:.2f}."
        )
    }


# --------------------------------------------------
# NODE 4: DECLINE
# --------------------------------------------------

def decline(state: CateringState) -> dict:

    return {
        "reply": (
            "Sorry, your catering booking has not been "
            "confirmed. Please contact the catering owner."
        )
    }


# --------------------------------------------------
# CONDITIONAL ROUTING
# --------------------------------------------------

def after_approval(state: CateringState) -> str:

    return (
        "operations"
        if state.get("approved")
        else "decline"
    )


# --------------------------------------------------
# GRAPH CONSTRUCTION
# --------------------------------------------------

builder = StateGraph(CateringState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(
    checkpointer=InMemorySaver()
)
