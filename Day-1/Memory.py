
import os
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

def ask(messages):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=messages
    )

    return response.choices[0].message.content

# Experiment 1: Without memory

print("WITHOUT MEMORY")
print("-------------------------")

first_response = ask([
    {"role": "user", "content": "My name is Ravi."}
])

print("User: My name is Ravi.")
print("AI:", first_response)

second_response = ask([
    {"role": "user", "content": "What is my name?"}
])

print("User: What is my name?")
print("AI:", second_response)

# Experiment 2: With conversation history

print("\nWITH MEMORY")
print("-------------------------")

messages = [
    {"role": "user", "content": "My name is Ravi."},
    {"role": "assistant", "content": first_response},
    {"role": "user", "content": "What is my name?"}
]

print("User: What is my name?")
print("AI:", ask(messages))
