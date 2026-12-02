
import csv
import os

from langchain_groq import ChatGroq
from dotenv import load_dotenv, find_dotenv


load_dotenv(find_dotenv(), override=True)

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)


DATA_CSV = "catering_orders.csv"

ORDER_FIELDS = [
    "name",
    "phone",
    "event_type",
    "event_date",
    "guest_count",
    "food_type",
    "menu_items",
    "service_type",
    "venue",
    "unit_price",
    "total",
    "notes"
]


def calculate_catering_totals(
    guest_count: int,
    food_type: str
) -> dict:

    food_type = food_type.strip().lower()

    if guest_count < 1:
        raise ValueError("Guest count must be at least 1.")

    if food_type == "veg":
        unit_price = 250

    elif food_type == "non-veg":
        unit_price = 350

    elif food_type == "mixed":
        unit_price = 300

    else:
        raise ValueError("Unsupported food type.")

    total = guest_count * unit_price

    return {
        "unit_price": unit_price,
        "total": total
    }


def save_order(order: dict):

    is_new = not os.path.exists(DATA_CSV)

    with open(
        DATA_CSV,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=ORDER_FIELDS
        )

        if is_new:
            writer.writeheader()

        writer.writerow({
            field: (
                ", ".join(order.get(field, []))
                if isinstance(order.get(field), list)
                else order.get(field, "")
            )
            for field in ORDER_FIELDS
        })

    print("Catering booking successfully saved.")
