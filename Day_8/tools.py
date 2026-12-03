import csv
import os
import json
import chromadb

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
from typing import Literal

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)

# ---------------- MENU (per person or package) ----------------
MENU = {
    "buffet package": 450,          # per person
    "plated dinner": 650,           # per person
    "cocktail reception": 350,      # per person
    "corporate lunch": 400,         # per person
    "wedding package": 900,         # per person (includes setup)
    "birthday party": 380           # per person
}

# ---------------- ORDER STORAGE ----------------
def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Save an approved catering order to CSV."""
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "name", "item", "guests", "date",
                "venue", "veg_only", "total"
            ]
        )
        if is_new:
            writer.writeheader()
        writer.writerow(order)


# ---------------- BUSINESS INFORMATION ----------------
HOURS = {
    "monday": "9 am to 7 pm",
    "tuesday": "9 am to 7 pm",
    "wednesday": "9 am to 7 pm",
    "thursday": "9 am to 7 pm",
    "friday": "9 am to 7 pm",
    "saturday": "10 am to 6 pm",
    "sunday": "Closed (events only by prior booking)"
}

FAQS = {
    "delivery": "We deliver and set up within 15 km. Delivery + setup fee is Rs 1,500. Free for orders above Rs 25,000.",
    "payment": "We accept UPI and bank transfer. 40% advance required to confirm the booking. Balance due 48 hours before event.",
    "cancellation": "Free cancellation up to 7 days before the event. 50% of advance is retained if cancelled within 7 days.",
    "notice": "Minimum 5 days notice required for most packages. Wedding packages need 15 days notice.",
    "veg": "All packages have fully vegetarian options at the same price.",
    "allergens": "Please inform us of any allergies at least 72 hours in advance. We can accommodate nut-free and gluten-free requests.",
    "staff": "Service staff are included in plated dinner and wedding packages. Buffet packages include 1 attendant per 30 guests.",
    "equipment": "Tables, chairs, basic crockery and cutlery are provided. Special décor or AV equipment is extra.",
    "tasting": "Complimentary tasting for orders above Rs 15,000 (up to 4 people).",
    "discounts": "Corporate and bulk discounts (50+ guests) require owner approval.",
    "venue": "We can cater at your venue or recommend partner venues. Venue charges are separate."
}


# ---------------- CHROMADB FAQ ----------------
client = chromadb.PersistentClient(path="data/chroma")

faq = client.get_or_create_collection(name="catering_faq")

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)


# ---------------- TOOLS ----------------

@tool
def get_price(item: str, guests: int = 1) -> str:
    """Get the total price for a catering package and number of guests."""
    price = MENU.get(item.lower().strip())

    if price is None:
        return f"'{item}' is not on the menu. Available packages: {', '.join(MENU)}."

    return f"{guests} guests × {item} = Rs {price * guests}"


@tool
def is_open(day: str) -> str:
    """Check the catering office opening hours for a particular weekday."""
    hours = HOURS.get(day.lower().strip())

    if not hours:
        return f"'{day}' is not a day of the week."

    return f"Office hours: {hours} on {day}."


@tool
def search_faq(question: str) -> str:
    """Search catering policies and FAQs."""
    results = faq.query(
        query_texts=[question],
        n_results=3
    )
    return "\n".join(results["documents"][0])


@tool
def capture_order(
    name: str,
    item: Literal[
        "buffet package",
        "plated dinner",
        "cocktail reception",
        "corporate lunch",
        "wedding package",
        "birthday party"
    ],
    guests: int,
    date: str,
    venue: str,
    veg_only: bool
) -> str:
    """
    Capture a complete catering order.

    Use this only after collecting:
    - Customer / contact name
    - Package name
    - Number of guests
    - Event date
    - Venue / location
    - Vegetarian only preference (yes/no)

    This tool does not save the order.
    """
    if guests < 10:
        return "Minimum 10 guests required for catering packages."

    order = {
        "name": name,
        "item": item,
        "guests": guests,
        "date": date,
        "venue": venue,
        "veg_only": veg_only,
        "total": MENU[item] * guests
    }

    return json.dumps(order)