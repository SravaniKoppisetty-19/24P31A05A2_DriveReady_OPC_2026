
import os
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

# Common system prompt
BASE_PROMPT = """
ROLE:
You are the assistant for GreenLeaf Plant Nursery.

FACTS:
Money Plant costs Rs 150.
Aloe Vera costs Rs 100.
Rose Plant costs Rs 200.
Snake Plant costs Rs 250.
Home delivery is available for orders above Rs 500.
"""

RULES = """
RULES:
Never promise an exact delivery time.
Never invent prices or delivery details.
If information is unavailable, say
"I will check with the nursery owner."
"""

FORMAT = """
FORMAT:
Reply politely in under 50 words.
"""

# System prompt without rules
WITHOUT_RULES = BASE_PROMPT + FORMAT

# System prompt with rules
WITH_RULES = BASE_PROMPT + RULES + FORMAT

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

question = "Can you deliver in 1 hour?"

print("Customer:", question)

print("\nWITHOUT RULES:")
print(ask(WITHOUT_RULES, question))

print("\nWITH RULES:")
print(ask(WITH_RULES, question))
