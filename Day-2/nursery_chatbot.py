
import os
import functools
from getpass import getpass
from openai import OpenAI, RateLimitError, APIConnectionError, APIError

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-20b"

# Business catalogue as a dictionary
CATALOGUE = {
    "money plant": 150,
    "aloe vera": 100,
    "rose plant": 200,
    "snake plant": 250
}

# System prompt
SYSTEM = f"""
ROLE:
You are the assistant for GreenLeaf Plant Nursery.

FACTS:
Plant catalogue and prices in rupees: {CATALOGUE}
Home delivery is available for orders above Rs 500.

RULES:
Never promise an exact delivery time.
Never invent prices or plant availability.
If information is unavailable, say
"I will check with the nursery owner."
Remember the customer's name and order during the chat.

FORMAT:
Reply politely in under 50 words.
Respond in English or Telugu matching the customer.
"""

# Decorator
def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}{args} -> {result}")
        return result
    return wrapper


# Function with type hints and docstring
@log_call
def get_price(item: str, qty: int = 1) -> int:
    """Return the total price for the selected plant quantity."""
    return CATALOGUE[item.lower().strip()] * qty


# Conversation memory
history = [{"role": "system", "content": SYSTEM}]

MAX_TURNS = 8


def chat(user_text: str) -> str:
    """Generate a response using recent conversation history."""

    history.append({
        "role": "user",
        "content": user_text
    })

    recent = [history[0]] + history[1:][-MAX_TURNS:]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=recent,
            temperature=0.3
        )

        reply = response.choices[0].message.content

    except RateLimitError:
        reply = "We are a little busy. Please try again later."

    except APIConnectionError:
        reply = "Unable to connect to the server. Please try again."

    except APIError:
        reply = "An API error occurred. Please check your configuration."

    history.append({
        "role": "assistant",
        "content": reply
    })

    return reply


# Test the price function
print("Total price for 3 Money Plants:",
      get_price("money plant", 3))

# Interactive chatbot
print("\nWelcome to GreenLeaf Plant Nursery!")
print("Type exit to close the chatbot.\n")

while True:

    text = input("You: ")

    if text.lower().strip() in ("bye", "exit", "quit"):
        print("Bot: Thank you for visiting GreenLeaf Plant Nursery!")
        break

    print("Bot:", chat(text))
