
import os
import csv
from pathlib import Path
from getpass import getpass

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

# Change temperature to 1.0
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=1.0
)

SYSTEM = """
ROLE:
You are the friendly assistant for GreenLeaf Plant Nursery.

FACTS:
Money Plant costs Rs 150.
Aloe Vera costs Rs 100.
Rose Plant costs Rs 200.
Snake Plant costs Rs 250.
Home delivery is available for orders above Rs 500.

RULES:
Never promise a delivery time or location.
Never invent plant prices or availability.
If information is unavailable, say
"I will check with the nursery owner."
Calculate totals carefully.
Whenever a customer requests a specific quantity of plants,
always include the total price in rupees.

FORMAT:
Reply politely in under 50 words.
Respond in English or Telugu matching the customer.
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])

chain = prompt | llm | StrOutputParser()


def run_tests():
    """Run all customer tests and return the pass rate."""

    file_path = Path(__file__).parent / "tests.csv"

    with open(file_path, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    passed = 0

    for row in rows:

        answer = chain.invoke({
            "history": [],
            "question": row["question"]
        })

        ok = row["must_include"].lower() in answer.lower()

        passed += ok

        print("Question:", row["question"])
        print("Answer:", answer)
        print("Result:", "PASS" if ok else "FAIL")
        print("--------------------------------")

    rate = (passed / len(rows)) * 100

    print("Passed:", passed, "/", len(rows))
    print(f"Pass Rate: {rate:.2f}%")

    return rate


# First test run
print("RUN 1 - TEMPERATURE 1.0")
print("==============================")

rate1 = run_tests()


# Second test run
print("\nRUN 2 - TEMPERATURE 1.0")
print("==============================")

rate2 = run_tests()


# Compare results
print("\nFINAL COMPARISON")
print("==============================")

print(f"Run 1 Pass Rate: {rate1:.2f}%")
print(f"Run 2 Pass Rate: {rate2:.2f}%")

if rate1 == rate2:
    print("Both runs have the same pass rate.")
else:
    print("Pass rates changed between the two runs.")
