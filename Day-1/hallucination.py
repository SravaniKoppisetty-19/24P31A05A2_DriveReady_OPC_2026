
import os
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

# System prompt without facts
WITHOUT_FACTS = """
You are the assistant for GreenLeaf Plant Nursery.
Reply politely to customer questions.
"""

# System prompt with facts
WITH_FACTS = """
You are the assistant for GreenLeaf Plant Nursery.

FACTS:
Money Plant costs Rs 150.
Aloe Vera costs Rs 100.
Rose Plant costs Rs 200.
Snake Plant costs Rs 250.
Home delivery is available for orders above Rs 500.

RULES:
Never invent prices or delivery locations.
If information is unavailable, say
"I will check with the nursery owner."

Reply politely in under 50 words.
"""

def ask(system_prompt, question):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]
    )

    return response.choices[0].message.content

question = "Do you deliver to Kakinada?"

print("Customer:", question)

print("\nWITHOUT FACTS:")
print(ask(WITHOUT_FACTS, question))

print("\nWITH FACTS:")
print(ask(WITH_FACTS, question))
