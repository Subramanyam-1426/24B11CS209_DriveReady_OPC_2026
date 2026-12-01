# Day 4 – Catering Booking Management Using AI Tools

## 1. Project Overview

Day 4 focuses on transforming the Catering AI Assistant into a tool-enabled business assistant.

Instead of only generating text responses, the AI agent can now interact with Python functions to perform specific tasks.

The system introduces menu price calculation, event booking collection, data validation and Google Sheets integration.

Customers can provide their event requirements through natural language. The agent collects the required information and saves a booking request in Google Sheets.

## 2. Objectives

- Understand the concept of AI agent tools.
- Create reusable functions using LangChain tools.
- Validate booking information using Pydantic.
- Calculate catering prices automatically.
- Collect event booking details.
- Integrate Google Sheets with the agent.
- Store customer booking requests.
- Understand tool calling and agent execution.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | AI model |
| LangChain | Agent creation |
| Pydantic | Data validation |
| Google Sheets | Booking storage |
| gspread | Google Sheets integration |
| Google Colab | Development environment |

## 4. System Architecture

Customer Message → AI Agent → Tool Selection → Price Calculation / Booking Validation → Google Sheets → Customer Response

## 5. Google Sheets Integration

Google Sheets is used as a simple booking database.

The application connects to Google Sheets using gspread and Google authentication.

The spreadsheet contains these fields:

| Column | Description |
|---|---|
| name | Customer name |
| event | Event type |
| menu | Selected catering package |
| guests | Number of guests |
| date | Event date |
| location | Event location |
| total | Estimated catering cost |
| status | Booking request status |

Example spreadsheet name:

`Catering Bookings`

## 6. Catering Menu Configuration

```python
MENU = {
    "veg basic": 250,
    "veg standard": 350,
    "veg premium": 500,
    "nonveg basic": 350,
    "nonveg standard": 450,
    "nonveg premium": 650
}
```

These are sample per-guest prices.

## 7. Pydantic Booking Model

Pydantic validates the information collected from customers.

```python
from typing import Literal
from pydantic import BaseModel, Field

class Booking(BaseModel):
    name: str

    event: Literal[
        "wedding",
        "birthday",
        "corporate",
        "private party"
    ]

    menu: Literal[
        "veg basic",
        "veg standard",
        "veg premium",
        "nonveg basic",
        "nonveg standard",
        "nonveg premium"
    ]

    guests: int = Field(ge=1)

    date: str

    location: str
```

This ensures that the booking information follows the expected structure.

## 8. Price Calculation Tool

The `get_price()` function calculates the total catering cost.

```python
from langchain.tools import tool

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate catering cost for a menu package and guest count."""

    price = MENU.get(item.lower().strip())

    if price is None:
        return "Requested menu package is unavailable."

    return f"Estimated total: Rs {price * qty}"
```

Example:

```python
print(get_price.invoke({
    "item": "veg standard",
    "qty": 200
}))
```

Expected estimated total:

`Rs 70000`

## 9. Booking Registration Tool

The `log_booking()` tool saves customer booking requests.

Before saving, the information is validated using the Booking model.

The tool collects:

- Customer name.
- Event type.
- Selected menu.
- Number of guests.
- Event date.
- Event location.

After validation, the estimated total is calculated and the request is added to Google Sheets.

The booking status should be recorded as:

`Pending owner confirmation`

Saving a request does not mean that the event date or catering service has been confirmed.

## 10. AI Agent Creation

The LangChain `create_agent()` function connects the language model with the available tools.

```python
from langchain.agents import create_agent

SYSTEM = """You are a friendly Catering Services assistant.

Facts: We provide wedding, birthday, corporate and private
event catering.

Rules:
Always use get_price for calculations.
Never invent prices or availability.
Collect name, event type, menu, guest count,
date and location before saving a request.
Never confirm bookings without owner verification.

Format: Reply politely in under 60 words."""

agent = create_agent(
    model=llm,
    tools=[get_price, log_booking],
    system_prompt=SYSTEM
)
```

The AI model determines when to use the available tools based on customer requests.

## 11. Sample Customer Interaction

**Customer:** I need catering for my wedding.

**Assistant:** Certainly! How many guests are expected, and what type of menu would you prefer?

**Customer:** 200 guests, veg standard.

**Assistant:** Please share your event date, location and name so I can prepare your booking request.

**Customer:** My name is Ravi. The event is on 24 December at Rajahmundry.

**Assistant:** Your request has been saved. The estimated cost is Rs 70,000. Final availability requires owner confirmation.

## 12. Key Learning Outcomes

- AI agent tool calling.
- LangChain tool creation.
- Pydantic validation.
- Google Sheets integration.
- Automated price calculations.
- Structured booking collection.
- External application integration.

## 13. Future Enhancements

- Real-time event availability checking.
- Customer payment integration.
- Automatic booking confirmation after owner approval.
- Email and WhatsApp notifications.
- Booking cancellation management.
- Invoice generation.
- Customer database integration.

## 14. Conclusion

Day 4 introduces practical business automation into the Catering AI Agent. The assistant can calculate prices, validate customer information and store catering booking requests using Google Sheets.