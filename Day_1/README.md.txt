# Day 1 – Basic Catering AI Assistant Using Groq API

## 1. Project Overview

Day 1 focuses on developing a basic AI-powered Catering Assistant using Python, LangChain and the Groq API.

The assistant acts as a virtual customer support representative for a catering business. It understands customer questions and provides responses based on predefined business information, rules and instructions.

The original bakery assistant is adapted into a catering assistant that handles enquiries related to event catering, food menus, customer requirements and booking availability.

## 2. Objectives

- Understand the fundamentals of AI agents.
- Connect a Large Language Model (LLM) using Groq API.
- Configure the Groq API key securely.
- Create a system prompt for a catering business.
- Develop a reusable question-answering function.
- Understand how system and human messages work.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Groq API | LLM communication |
| LangChain | Model interaction |
| Google Colab | Development environment |
| GPT-OSS-120B | Conversational AI model |

## 4. System Architecture

Customer Question → System Prompt → Groq LLM → AI Response → Customer

## 5. API Configuration

The Groq API key is configured using Google Colab Secrets.

Secret name:

`GROQ_API_KEY`

The application retrieves the API key securely and initializes the ChatGroq model.

## 6. Catering System Prompt

The system prompt defines the identity, responsibilities and behaviour of the catering assistant.

```python
SYSTEM = """You are the assistant for a Catering Services Business.

Facts: We provide catering for weddings, birthdays, corporate events
and private parties. We offer vegetarian and non-vegetarian menus.
Customers can customize menus. Bookings require advance notice.

Rules: Never confirm bookings without checking availability.
Never promise exact delivery or serving times.
Never invent prices. If you do not know, say so.

Format: Reply politely in under 60 words."""
```

## 7. Ask Function

The `ask()` function sends customer questions to the LLM together with the system instructions.

```python
def ask(question):
    return llm.invoke([
        ("system", SYSTEM),
        ("human", question)
    ]).content
```

## 8. Testing the Assistant

```python
print(ask("Can I book catering for tomorrow?"))
```

### Expected Behaviour

The assistant should ask the customer for:
- Event type
- Number of guests
- Event date
- Event location
- Menu preference

It must not automatically confirm the booking.

## 9. Additional API Demonstration

The original notebook also demonstrates the Groq Prompt Guard model.

Prompt Guard is used to identify potentially malicious prompt-injection attempts. It is a separate security demonstration, not the main conversational catering model.

## 10. Key Learning Outcomes

- Understanding LLMs and AI assistants.
- Configuring API credentials.
- Creating system prompts.
- Sending messages to Groq models.
- Generating business-specific responses.
- Handling customer enquiries.

## 11. Future Enhancements

- Catering menu recommendations.
- Automatic price estimation.
- Customer booking management.
- FAQ retrieval.
- Conversation memory.

## 12. Conclusion

Day 1 establishes the foundation of the Catering AI Agent. The assistant can understand customer enquiries and respond according to predefined catering business instructions.