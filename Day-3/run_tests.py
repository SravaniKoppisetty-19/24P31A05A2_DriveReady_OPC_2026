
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


def run_tests(path: str = "tests.csv") -> None:
    """Test the assistant and calculate the pass rate."""

    file_path = Path(__file__).parent / path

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
        print("Expected:", row["must_include"])
        print("Result:", "PASS" if ok else "FAIL")
        print("-----------------------------------")

    print("\nFINAL TEST RESULTS")
    print("Total Tests:", len(rows))
    print("Passed:", passed)
    print("Failed:", len(rows) - passed)

    print(f"Pass Rate: {passed / len(rows):.0%}")


run_tests()
