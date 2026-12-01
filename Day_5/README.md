# Day 5 – Catering FAQ Retrieval and Customer Memory Using ChromaDB

## 1. Project Overview

Day 5 improves the Catering AI Agent by introducing a knowledge base and persistent conversation memory.

Customers frequently ask questions about catering services, menu customization, payment methods, advance bookings, cancellation policies, transportation and serving arrangements.

Instead of manually writing answers for every question, the system stores business information in a vector database and retrieves relevant information when customers ask questions.

ChromaDB is used to store and search catering FAQs.

LangGraph's InMemorySaver is used to maintain separate conversation histories for different customers.

## 2. Objectives

- Understand vector databases.
- Integrate ChromaDB with Python.
- Store catering FAQs.
- Perform semantic similarity searches.
- Create a reusable FAQ search tool.
- Integrate FAQ retrieval with LangChain agents.
- Implement customer-specific conversation memory.
- Combine business knowledge retrieval with conversational AI.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Groq API | LLM responses |
| ChromaDB | Vector database |
| LangChain | Agent and tool integration |
| LangGraph | Conversation checkpointing |
| InMemorySaver | Conversation memory |

## 4. Catering FAQ Knowledge Base

The system maintains predefined business information.

Example FAQ categories:

| Category | Information |
|---|---|
| Booking | Booking requirements |
| Advance | Advance booking requirements |
| Payment | Available payment methods |
| Cancellation | Cancellation policy |
| Menu | Menu customization |
| Vegetarian | Vegetarian food availability |
| Non-vegetarian | Non-vegetarian food availability |
| Delivery | Transportation arrangements |
| Staff | Serving staff availability |
| Large events | Large-event arrangements |

All FAQ entries should contain verified business information. Unknown policies should be marked for owner confirmation.

## 5. Initialize ChromaDB

```python
import chromadb

db_client = chromadb.Client()

faq = db_client.get_or_create_collection(
    name="catering_faq"
)
```

This creates or retrieves a collection named `catering_faq`.

## 6. Store Catering FAQs

```python
FAQS = {
    "booking": "Customers must provide event type, date, guest count and location.",

    "payment": "Payment methods must be confirmed with the owner.",

    "cancellation": "Cancellation policy must be confirmed with the owner.",

    "vegetarian": "Vegetarian catering packages are available.",

    "nonvegetarian": "Non-vegetarian catering packages are available.",

    "customization": "Customized menus are subject to owner approval.",

    "delivery": "Transportation arrangements depend on event location.",

    "staff": "Serving staff availability must be confirmed with the owner."
}

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)
```

The `upsert()` operation adds new information or updates existing FAQ entries.

## 7. Semantic FAQ Search

ChromaDB searches for information based on the meaning of the customer's question.

```python
results = faq.query(
    query_texts=["Do you provide vegetarian food?"],
    n_results=3
)

print(results["documents"][0])
```

This helps the agent retrieve relevant information even when the customer's wording differs from the stored FAQ.

## 8. Create FAQ Search Tool

A LangChain tool is created to allow the AI agent to search the FAQ database.

```python
from langchain.tools import tool

@tool
def search_faq(question: str) -> str:
    """Search catering policies and FAQs."""

    results = faq.query(
        query_texts=[question],
        n_results=3
    )

    return "\n".join(results["documents"][0])
```

The agent can call this tool whenever a customer asks about business policies.

## 9. Conversation Memory Using LangGraph

LangGraph's InMemorySaver stores conversation checkpoints.

```python
from langgraph.checkpoint.memory import InMemorySaver

memory = InMemorySaver()
```

The agent uses a unique thread ID for each customer.

Example:

- `ravi` – Ravi's conversation.
- `sravani` – Sravani's conversation.

This keeps their conversation histories separate.

## 10. Integrate FAQ, Tools and Memory

The agent uses the following tools:

- `get_price` – Calculates menu prices.
- `is_available` or an equivalent verified availability tool – Checks actual availability, if implemented.
- `log_booking` – Saves booking requests.
- `search_faq` – Retrieves business policies.

The agent can use these tools based on customer requirements.

## 11. Sample Customer Interaction

**Customer 1:** Hi, I am Ravi. Do you provide vegetarian catering?

**Assistant:** Yes, vegetarian catering packages are available. Would you like to know about our packages?

**Customer 1:** What is my name?

**Assistant:** Your name is Ravi.

**Customer 2:** Do you provide serving staff?

**Assistant:** Serving staff availability needs to be confirmed with the owner.

## 12. Key Learning Outcomes

- Vector database concepts.
- ChromaDB collections.
- Semantic search.
- FAQ retrieval.
- LangChain tool integration.
- Conversation checkpointing.
- Customer-specific memory.
- Retrieval-Augmented Generation (RAG) fundamentals.

## 13. Future Enhancements

- Upload catering menus as PDF documents.
- Add multilingual FAQ retrieval.
- Store customer history in a permanent database.
- Improve semantic search accuracy.
- Add menu recommendations.
- Integrate a real availability calendar.
- Retrieve information from multiple business documents.

## 14. Conclusion

Day 5 introduces knowledge retrieval and customer-specific memory into the Catering AI Agent. The system can retrieve relevant catering information from a knowledge base and maintain separate conversations for different customers.