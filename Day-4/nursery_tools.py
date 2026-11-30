
import os
from getpass import getpass

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

# Business catalogue
CATALOGUE = {
    "money plant": 150,
    "aloe vera": 100,
    "rose plant": 200,
    "snake plant": 250
}


# Tool 1: Price calculation
@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate the total price in rupees for a plant.

    Args:
        item: Plant name, for example "money plant".
        qty: Number of plants, for example 3.
    """

    price = CATALOGUE.get(item.lower().strip())

    if price is None:
        return f"{item} is not in our catalogue."

    if qty < 1:
        return "Quantity must be at least 1."

    return f"{qty} x {item} = Rs {price * qty}"


# Tool 2: Catalogue availability
@tool
def is_available(item: str) -> str:
    """Check whether a plant is listed in the catalogue.

    Args:
        item: Plant name, for example "aloe vera".
    """

    if item.lower().strip() in CATALOGUE:
        return f"{item} is listed in our catalogue."

    return f"{item} is not in our catalogue."


# System prompt
SYSTEM = """
ROLE:
You are the friendly assistant for GreenLeaf Plant Nursery.

FACTS:
Home delivery is available for orders above Rs 500.

RULES:
Always use get_price for price calculations.
Always use is_available for catalogue enquiries.
Catalogue listing does not guarantee current stock.
Never invent prices or stock availability.
Never promise a delivery time.
If information is unavailable, say
"I will check with the nursery owner."

FORMAT:
Reply politely in under 60 words.
Respond in English or Telugu matching the customer.
"""

# Create agent with tools
agent = create_agent(
    model=llm,
    tools=[get_price, is_available],
    system_prompt=SYSTEM
)

print("Welcome to GreenLeaf Plant Nursery AI Agent!")
print("Type exit to stop.\n")

while True:

    question = input("You: ")

    if question.lower().strip() in ("exit", "bye", "quit"):
        print("Bot: Thank you for visiting GreenLeaf!")
        break

    try:
        result = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        }, config={"recursion_limit": 15})

        print("Bot:", result["messages"][-1].content)

    except Exception as e:
        print("Error:", e)
        print("Bot: Please try again.")
