
import os
import csv
from pathlib import Path
from getpass import getpass

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3
)

# Original system prompt
ORIGINAL_SYSTEM = """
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

FORMAT:
Reply politely in under 50 words.
Respond in English or Telugu matching the customer.
"""

# Improve one rule in the system prompt
IMPROVED_SYSTEM = ORIGINAL_SYSTEM.replace(
    "Calculate totals carefully.",
    "Calculate totals carefully. Whenever a customer requests "
    "a specific quantity of plants, always include the total "
    "price in rupees."
)


def run_tests(system_prompt):
    """Run customer test cases and return the pass rate."""

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder("history"),
        ("human", "{question}")
    ])

    chain = prompt | llm | StrOutputParser()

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

    pass_rate = (passed / len(rows)) * 100

    print("Passed:", passed, "/", len(rows))
    print(f"Pass Rate: {pass_rate:.2f}%")

    return pass_rate


# Test original prompt
print("ORIGINAL PROMPT RESULTS")
print("==============================")

original_rate = run_tests(ORIGINAL_SYSTEM)


# Test improved prompt
print("\nIMPROVED PROMPT RESULTS")
print("==============================")

improved_rate = run_tests(IMPROVED_SYSTEM)


# Compare results
print("\nFINAL COMPARISON")
print("==============================")

print(f"Original Pass Rate: {original_rate:.2f}%")
print(f"Improved Pass Rate: {improved_rate:.2f}%")

difference = improved_rate - original_rate

if difference > 0:
    print(f"Pass rate increased by {difference:.2f} percentage points.")

elif difference < 0:
    print(f"Pass rate decreased by {abs(difference):.2f} percentage points.")

else:
    print("No change in pass rate.")
