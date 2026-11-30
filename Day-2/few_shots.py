
import os
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

def classify(new_message):

    messages = [
        {
            "role": "system",
            "content": "Classify the customer message for GreenLeaf Plant Nursery using only one word: order, question or complaint."
        },

        # Example 1
        {"role": "user", "content": "I need two Money Plants."},
        {"role": "assistant", "content": "order"},

        # Example 2
        {"role": "user", "content": "What is the price of Aloe Vera?"},
        {"role": "assistant", "content": "question"},

        # Example 3
        {"role": "user", "content": "The plant I received was damaged."},
        {"role": "assistant", "content": "complaint"},

        # New customer message
        {"role": "user", "content": new_message}
    ]

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=messages
    )

    return response.choices[0].message.content


# Five new customer messages

test_messages = [
    "I want to buy three Rose Plants.",
    "Do you deliver to Kakinada?",
    "My plant arrived with broken leaves.",
    "Please book two Snake Plants for me.",
    "How much does a Money Plant cost?"
]

print("FEW-SHOT PROMPTING EXPERIMENT")
print("------------------------------")

for message in test_messages:
    print("Customer:", message)
    print("Category:", classify(message))
    print()
