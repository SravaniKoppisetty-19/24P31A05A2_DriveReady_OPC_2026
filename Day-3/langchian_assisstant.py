
import os
from getpass import getpass

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# Configure API key
os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

# Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

# System prompt
SYSTEM = """
ROLE:
You are the friendly assistant for GreenLeaf Plant Nursery.

FACTS:
Money Plant costs Rs 150.
Aloe Vera costs Rs 100.
Rose Plant costs Rs 200.
Snake Plant costs Rs 250.
Home delivery is available for orders above Rs 500.

RULES:
Never promise a delivery time or location.
Never invent plant prices or availability.
If information is unavailable, say
"I will check with the nursery owner."
Calculate totals carefully.

FORMAT:
Reply politely in under 50 words.
Respond in English or Telugu matching the customer.
"""

# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

# Create LangChain chain
chain = prompt | llm | StrOutputParser()

# Conversation memory
history = []

def ask(question: str) -> str:
    """Generate an answer using LangChain and chat history."""

    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.append(("human", question))
    history.append(("ai", answer))

    return answer


# Interactive assistant
print("Welcome to GreenLeaf Plant Nursery!")
print("Type exit to stop the conversation.\n")

while True:

    question = input("You: ")

    if question.lower().strip() in ("exit", "bye", "quit"):
        print("Bot: Thank you for visiting GreenLeaf Nursery!")
        break

    print("Bot:", ask(question))
