
import os
from getpass import getpass
from openai import OpenAI

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

client = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

def ask(question):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.2,
        messages=[
            {
                "role": "system",
                "content": "You are GreenLeaf Plant Nursery assistant. Money Plant costs Rs 150. Reply in the customer's language."
            },
            {"role": "user", "content": question}
        ]
    )

    print("Question:", question)
    print("Response:", response.choices[0].message.content)
    print("Prompt Tokens:", response.usage.prompt_tokens)
    print("Completion Tokens:", response.usage.completion_tokens)
    print("Total Tokens:", response.usage.total_tokens)

    return response.usage.prompt_tokens

print("ENGLISH")
print("-------------------------")
english_tokens = ask("What is the price of a Money Plant?")

print("\nTELUGU")
print("-------------------------")
telugu_tokens = ask("మనీ ప్లాంట్ ధర ఎంత?")

print("\nTOKEN COMPARISON")
print("-------------------------")
print("English Tokens:", english_tokens)
print("Telugu Tokens:", telugu_tokens)

if telugu_tokens > english_tokens:
    print("Telugu consumes more prompt tokens.")
elif english_tokens > telugu_tokens:
    print("English consumes more prompt tokens.")
else:
    print("Both consume equal prompt tokens.")
