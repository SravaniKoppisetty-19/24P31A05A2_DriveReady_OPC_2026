
import os
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

MAX_TURNS = 2

SYSTEM = """
You are the assistant for GreenLeaf Plant Nursery.

FACTS:
Money Plant costs Rs 150.
Aloe Vera costs Rs 100.
Rose Plant costs Rs 200.
Snake Plant costs Rs 250.

RULES:
Never invent information.
If you do not know something, say so.

FORMAT:
Reply politely and briefly.
"""

history = []

def chat(text):

    messages = [
        {"role": "system", "content": SYSTEM}
    ] + history + [
        {"role": "user", "content": text}
    ]

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=messages
    )

    reply = response.choices[0].message.content

    # Store customer message and AI response
    history.append({"role": "user", "content": text})
    history.append({"role": "assistant", "content": reply})

    # Keep only the latest two conversation turns
    history[:] = history[-2 * MAX_TURNS:]

    return reply


questions = [
    "My name is Ravi.",
    "What is the price of a Money Plant?",
    "Do you sell Aloe Vera?",
    "What is the price of a Rose Plant?",
    "What is my name?"
]

for question in questions:
    print("Customer:", question)
    print("Assistant:", chat(question))
    print()

print("FINAL CONVERSATION HISTORY:")
for message in history:
    print(message["role"], ":", message["content"])
