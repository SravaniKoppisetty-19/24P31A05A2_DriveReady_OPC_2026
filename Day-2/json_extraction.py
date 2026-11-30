
import os
import json
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM = """
You are an order extraction assistant for GreenLeaf Plant Nursery.

Extract order details from the customer's message.

Return ONLY valid JSON with the following keys:

name (text)
item (text)
qty (number)
date (text)
with_pot (true or false)

If any information is missing, use null.
Do not include explanations or markdown.
"""

customer_message = """
Hi, my name is Ravi.
I need 3 Money Plants for Friday with pots.
"""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": customer_message}
    ]
)

reply = response.choices[0].message.content

print("CUSTOMER MESSAGE:")
print(customer_message)

print("\nJSON RESPONSE:")
print(reply)

# Convert JSON into Python dictionary
try:
    order = json.loads(reply)

    print("\nEXTRACTED ORDER DETAILS:")
    print("Customer Name:", order["name"])
    print("Plant:", order["item"])
    print("Quantity:", order["qty"])
    print("Date:", order["date"])
    print("With Pot:", order["with_pot"])

except (json.JSONDecodeError, KeyError, TypeError):
    print("Error: Invalid JSON or missing order details.")
