# Day 2 – Catering Menu Management and Price Estimation Using Groq API

## 1. Project Overview

Day 2 extends the basic Catering AI Assistant by introducing menu management, customer order information, JSON data handling and automatic price estimation.

The system maintains a collection of catering packages with predefined per-person prices. Customers can select a package and specify the number of guests to calculate the estimated catering cost.

The assistant also maintains conversation history so that it can remember information shared during the current conversation.

## 2. Objectives

- Understand direct API integration using the OpenAI-compatible Groq endpoint.
- Manage catering menus using Python dictionaries.
- Store booking information using dictionaries.
- Understand JSON serialization and deserialization.
- Implement reusable price calculation functions.
- Maintain conversation history.
- Handle API errors and rate limits.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Groq API | AI response generation |
| OpenAI Python SDK | Groq-compatible API communication |
| JSON | Booking data representation |
| Google Colab | Development environment |

## 4. Catering Menu Management

The application stores catering packages and their prices in a Python dictionary.

The following are sample prices for demonstration purposes.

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

Each menu package contains a price per guest.

## 5. Accessing Menu Information

Python dictionary operations are used to retrieve menu prices.

```python
MENU["veg basic"]

MENU.get("special buffet", "Menu package not available")
```

Using `get()` helps avoid errors when a requested menu package does not exist.

## 6. Customer Booking Information

A dictionary is used to store the customer's booking details.

```python
booking = {
    "name": "Ravi",
    "event": "Wedding",
    "menu": "veg standard",
    "guests": 200,
    "date": "24 December",
    "location": "Rajahmundry"
}
```

The booking contains customer information, event details, selected menu and guest count.

## 7. Automatic Price Calculation

The total estimated catering cost is calculated by multiplying the per-person price by the number of guests.

Formula:

**Total Cost = Price Per Plate × Number of Guests**

Example:

```python
total = booking["guests"] * MENU[booking["menu"]]

print(total)
```

Expected output:

```text
70000
```

## 8. JSON Data Handling

JSON is used to convert Python dictionaries into JSON strings and back into Python objects.

```python
import json

text = json.dumps(booking)

back = json.loads(text)

print(text)
print(back)
```

This makes booking information easier to exchange with external applications and APIs.

## 9. Price Calculation Function

A reusable function is created to calculate catering costs.

```python
def get_price(item: str, qty: int = 1) -> int:
    return MENU[item.lower().strip()] * qty

print(get_price("veg standard", 200))
```

Expected output:

```text
70000
```

A safer version handles unavailable menu packages:

```python
def get_price(item, qty=1):
    item = item.lower().strip()

    if item not in MENU:
        return "This menu package is not available."

    return MENU[item] * qty
```

## 10. Conversation History and Error Handling

The assistant stores recent messages in a conversation history list.

It also handles common API problems such as:
- Rate-limit errors.
- API connection failures.
- Temporary service unavailability.

The conversation history is limited to recent turns to avoid sending unnecessary messages with every API request.

## 11. Sample Customer Interaction

**Customer:** I need catering for 200 guests.

**Assistant:** Sure! Would you prefer a vegetarian or non-vegetarian package?

**Customer:** Veg standard.

**Assistant:** The estimated cost is Rs 70,000 for 200 guests, based on Rs 350 per plate.

## 12. Key Learning Outcomes

- Python dictionary operations.
- JSON serialization and deserialization.
- API integration using the OpenAI SDK.
- Price estimation logic.
- Conversation history management.
- Error handling and decorators.

## 13. Future Enhancements

- Dynamic menu management.
- Custom food combinations.
- Event-based pricing.
- GST and additional service charges.
- Booking database integration.
- Customer-specific discounts.

## 14. Conclusion

Day 2 introduces the business logic of the Catering AI Agent. It can manage sample catering packages, calculate estimated prices and represent customer booking details in JSON format.