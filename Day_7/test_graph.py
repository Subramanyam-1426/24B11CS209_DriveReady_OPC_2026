
import uuid
import csv
import os

from langgraph.types import Command
from graph import graph


DATA_CSV = "catering_orders.csv"


def row_count():

    if not os.path.exists(DATA_CSV):
        return 0

    with open(DATA_CSV, encoding="utf-8") as f:
        return sum(1 for _ in csv.DictReader(f))


def invoke_with_approval(message, owner_answer):

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        }
    }

    result = graph.invoke(
        {"message": message},
        config
    )

    if "__interrupt__" in result:

        payload = result["__interrupt__"][0].value
        order = payload["order"]

        print("  [INTERRUPT] Owner approval required")

        print(
            f"  {order['name']} | "
            f"{order['event_type']} | "
            f"{order['guest_count']} guests | "
            f"Rs {order['total']}"
        )

        print(f"  Owner decision: {owner_answer}")

        result = graph.invoke(
            Command(resume=owner_answer),
            config
        )

    return result


if __name__ == "__main__":

    message = (
        "My name is Rahul. My phone number is 9876543210. "
        "I need catering for a wedding on 20 December 2026. "
        "There will be 200 guests. I need veg food. "
        "Menu items are biryani, paneer curry, dal, "
        "rice, chapati and sweets. "
        "I need buffet service at Rajahmundry. "
        "Please arrange drinking water also."
    )

    print("Before test:", row_count())

    result = invoke_with_approval(message, "yes")

    print("\nFinal result:")
    print(result["reply"])

    print("\nAfter test:", row_count())
