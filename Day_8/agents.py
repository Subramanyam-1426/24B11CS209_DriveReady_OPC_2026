import logging
from typing import Literal
from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import (
    llm,
    MENU,
    get_price,
    is_open,
    search_faq,
    capture_order,
    save_order
)

log = logging.getLogger("team")


# ---------------- SALES AGENT ----------------

SALES_PROMPT = """
You are Sales & Support for Royal Feast Catering.

Your responsibilities:

1. Answer customer questions about prices, timings and policies.
2. Use get_price for package prices.
3. Use is_open for office hours.
4. Use search_faq for business policies.
5. Never invent business information.

ORDER HANDLING:

The following details are compulsory:
- Customer / contact name
- Package name
- Number of guests
- Event date
- Venue / location
- Vegetarian only preference (yes or no)

Available packages:
- buffet package
- plated dinner
- cocktail reception
- corporate lunch
- wedding package
- birthday party

If the customer wants to book:
- Collect missing information by asking questions.
- Do not assume missing information.
- Calculate the price using get_price.
- Once ALL six details are available, call capture_order.
- Tell the customer the total.
- Explain that the booking needs owner approval.

Never claim a booking is confirmed before owner approval.

For general questions, respond normally without calling
an unnecessary order tool.

Keep responses under 70 words.
"""

sales_agent = create_agent(
    model=llm,
    tools=[
        get_price,
        is_open,
        search_faq,
        capture_order
    ],
    system_prompt=SALES_PROMPT
)


def sales(state: dict) -> dict:

    result = sales_agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": state["message"]
            }
        ]
    })

    messages = result["messages"]
    reply = messages[-1].content

    update = {
        "reply": reply,
        "done": state.get("done", []) + ["sales"]
    }

    # Extract the order from the capture_order tool call
    for message in messages:
        if not hasattr(message, "tool_calls"):
            continue

        for call in message.tool_calls:
            if call["name"] == "capture_order":
                args = call["args"]

                order = {
                    "name": args["name"],
                    "item": args["item"],
                    "guests": args["guests"],
                    "date": args["date"],
                    "venue": args["venue"],
                    "veg_only": args["veg_only"],
                    "total": MENU[args["item"]] * args["guests"]
                }

                update["order"] = order
                log.info("sales: complete order captured")

    return update


# ---------------- MARKETING AGENT ----------------

def marketing(state: dict) -> dict:

    post = llm.invoke([
        (
            "system",
            "You write short, warm Instagram posts for Royal Feast Catering. "
            "Keep under 45 words. Never invent prices or offers."
        ),
        ("human", state["message"])
    ]).content

    log.info("marketing: draft post written")

    return {
        "post": post,
        "reply": "Draft post for you to review:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


# ---------------- OWNER APPROVAL ----------------

def owner_approval(state: dict) -> dict:

    decision = interrupt({
        "question": "Approve this catering booking?",
        "order": state["order"]
    })

    approved = str(decision).strip().lower() in ("yes", "y")

    log.info("owner_approval: approved=%s", approved)

    return {
        "approved": approved
    }


# ---------------- OPERATIONS AGENT ----------------

def operations(state: dict) -> dict:

    order = state["order"]

    # Save only after owner approval
    save_order(order)

    invoice = (
        f"INVOICE - Royal Feast Catering\n"
        f"Client      : {order['name']}\n"
        f"Package     : {order['item']}"
        f"{' (Vegetarian)' if order['veg_only'] else ''}\n"
        f"Guests      : {order['guests']}\n"
        f"Event Date  : {order['date']}\n"
        f"Venue       : {order['venue']}\n"
        f"Total       : Rs {order['total']}"
    )

    log.info("operations: order saved")

    return {
        "invoice": invoice,
        "reply": f"Booking confirmed, {order['name']}!\n\n{invoice}",
        "done": state.get("done", []) + ["operations"]
    }


# ---------------- DECLINE ORDER ----------------

def decline(state: dict) -> dict:

    log.info("decline: owner rejected order")

    return {
        "reply": (
            "Sorry, we cannot confirm this booking at the moment. "
            "Our team will contact you shortly with alternatives."
        ),
        "done": state.get("done", []) + ["decline"]
    }