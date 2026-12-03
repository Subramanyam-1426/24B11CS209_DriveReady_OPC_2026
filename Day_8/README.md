# Royal Feast Catering – Multi-Agent System

A LangGraph-based multi-agent application for managing catering inquiries, bookings, and operations.

Inspired by the Sweet Crumbs bakery system, this version is adapted for a full catering business with packages, guest counts, venues, and owner approval workflow.

---

## Features

- **Sales Agent**
  Answers questions about prices, office hours, and policies. Collects complete booking details and captures orders.

- **Marketing Agent**
  Generates short Instagram-style posts when the owner requests content (messages starting with `Owner:`).

- **Owner Approval**
  Human-in-the-loop step. Every booking must be approved by the owner before it is saved.

- **Operations Agent**
  Saves approved orders to CSV and generates a clean invoice.

- **FAQ Search**
  Uses ChromaDB for semantic search over business policies (delivery, payment, cancellation, etc.).

---

## Project Structure
├── app.py              # CLI entry point

├── team.py             # LangGraph supervisor + routing

├── agents.py           # Sales, Marketing, Operations, Approval agents

├── tools.py            # Tools, menu, FAQ, order storage

├── requirements.txt

├── .env                # GROQ_API_KEY (create this)

├── team.log            # Runtime logs

└── data/

├── orders.csv      # Saved bookings

└── chroma/         # FAQ vector store