import logging

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)

log = logging.getLogger("team")


# ---------------- TEAM STATE ----------------

class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


# ---------------- SUPERVISOR ----------------

def supervisor(state: TeamState) -> dict:

    done = state.get("done", [])

    if "approved" in state:
        nxt = "FINISH"
        why = "order processing completed"

    elif "decline" in done:
        nxt = "FINISH"
        why = "owner declined order"

    elif "operations" in done:
        nxt = "FINISH"
        why = "order saved"

    elif "marketing" in done:
        nxt = "FINISH"
        why = "marketing draft completed"

    elif "order" in state:
        nxt = "owner_approval"
        why = "complete order needs owner approval"

    elif "sales" in done:
        nxt = "FINISH"
        why = "customer query answered"

    elif state["message"].strip().lower().startswith("owner:"):
        nxt = "marketing"
        why = "owner requested marketing work"

    else:
        nxt = "sales"
        why = "customer request"

    log.info("supervisor -> %s (%s)", nxt, why)

    return {"next": nxt}


# ---------------- ROUTING ----------------

def route(state: TeamState) -> str:
    return state["next"]


def after_approval(state: TeamState) -> str:
    if state["approved"]:
        return "operations"
    return "decline"


# ---------------- GRAPH ----------------

builder = StateGraph(TeamState)

builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "owner_approval": "owner_approval",
        "FINISH": END
    }
)

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

for name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(name, "supervisor")


# ---------------- COMPILE ----------------

graph = builder.compile(
    checkpointer=InMemorySaver()
)