# Day 3 – Conversation Memory and Automated Testing for Catering AI Agent

## 1. Project Overview

Day 3 focuses on improving the Catering AI Assistant by implementing conversational memory using LangChain.

A basic chatbot responds to individual questions without necessarily remembering previous interactions. Conversation memory allows the assistant to retain earlier customer messages and use them when answering follow-up questions.

This day also introduces automated testing to evaluate whether the assistant produces responses containing expected information.

## 2. Objectives

- Understand LangChain chat models.
- Integrate Groq with LangChain.
- Create reusable chat prompt templates.
- Implement conversation history.
- Use MessagesPlaceholder.
- Understand output parsers.
- Create automated test cases.
- Evaluate AI responses.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| LangChain | Conversation workflow |
| LangChain-Groq | Groq model integration |
| Groq API | LLM responses |
| CSV | Test case storage |
| Google Colab | Development environment |

## 4. Model Initialization

The Groq API key is loaded from Google Colab Secrets.

```python
import os
from google.colab import userdata

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)
```

## 5. Catering System Prompt

The assistant is configured with catering-related facts.

```python
SYSTEM = """ROLE: You are a friendly Catering Services assistant.

FACTS: Veg Basic Rs 250, Veg Standard Rs 350,
Veg Premium Rs 500, Nonveg Basic Rs 350,
Nonveg Standard Rs 450, Nonveg Premium Rs 650.
Prices are per guest.

RULES: Never confirm availability without verification.
Never invent prices or timings.
If information is unavailable, say
"I'll check with the owner."

FORMAT: Under 50 words, friendly, English or Telugu."""
```

The prices are demonstration values and should be replaced with verified business prices.

## 6. Chat Prompt Template

LangChain's ChatPromptTemplate is used to define the structure of the conversation.

MessagesPlaceholder is used to insert the previous conversation history.

```python
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()
```

## 7. Conversation Memory

The conversation history is maintained using a Python list.

```python
history = []

def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer
```

This allows the assistant to use previously shared information.

## 8. Testing Conversation Memory

```python
print(ask("Hi, I am Ravi. I need wedding catering."))

print(ask("There will be 200 guests."))

print(ask("What is my name?"))
```

Expected behaviour:

The assistant should remember that the customer's name is Ravi.

## 9. Automated Testing

Automated testing helps verify whether the assistant provides responses containing expected keywords.

A CSV file is used to store test questions and expected keywords.

Example:

| question | must_include |
|---|---|
| What is veg standard price? | 350 |
| Do you provide vegetarian food? | vegetarian |
| Can I book for tomorrow? | availability |
| What is the total for 100 guests? | 35000 |

The testing function:

```python
import csv

def run_tests(path="/content/catering_test.csv"):
    rows = list(csv.DictReader(open(path)))
    passed = 0

    for row in rows:
        answer = chain.invoke({
            "history": [],
            "question": row["question"]
        })

        ok = row["must_include"].lower() in answer.lower()

        passed += ok

        print(
            "PASS" if ok else "FAIL",
            "|",
            row["question"],
            "->",
            answer[:70]
        )

    print(f"\n{passed}/{len(rows)} passed")
```

## 10. Key Learning Outcomes

- LangChain prompt templates.
- Conversation memory.
- Message placeholders.
- Output parsing.
- Context-aware customer interactions.
- CSV-based automated testing.
- Basic response evaluation.

## 11. Future Enhancements

- Persistent conversation storage.
- Multiple customer sessions.
- Better evaluation metrics.
- Automated booking data extraction.
- Conversation summarization.
- Multilingual customer support.

## 12. Conclusion

Day 3 makes the Catering AI Agent more interactive by introducing conversation history and automated testing. The assistant can remember customer information and handle follow-up questions more effectively.