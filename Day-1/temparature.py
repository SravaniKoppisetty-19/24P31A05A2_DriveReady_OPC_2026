
import os
from getpass import getpass
from openai import OpenAI

if not os.environ.get("GROQ_API_KEY"):
    os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ")

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

def generate_tagline(temperature):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=temperature,
        messages=[
            {
                "role": "system",
                "content": "You are a creative marketing assistant."
            },
            {
                "role": "user",
                "content": "Write a tagline for GreenLeaf Plant Nursery. Give only one tagline."
            }
        ]
    )
    return response.choices[0].message.content

# Low temperature
print("TEMPERATURE: 0.2")
print("-------------------------")

for i in range(3):
    print(i + 1, generate_tagline(0.2))

# High temperature
print("\nTEMPERATURE: 1.2")
print("-------------------------")

for i in range(3):
    print(i + 1, generate_tagline(1.2))
