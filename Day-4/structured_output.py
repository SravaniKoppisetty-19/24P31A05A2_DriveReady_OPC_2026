
import os
from getpass import getpass
from typing import Literal

from pydantic import BaseModel, Field
from langchain_groq import ChatGroq

os.environ["GROQ_API_KEY"] = getpass("Enter Groq API Key: ").strip()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

CATALOGUE = {
    "money plant": 150,
    "aloe vera": 100,
    "rose plant": 200,
    "snake plant": 250
}


# Pydantic order class
class Order(BaseModel):
    """A plant order extracted from a customer's message."""

    name: str = Field(
        description="Customer name",
        min_length=1
    )

    item: Literal[
        "money plant",
        "aloe vera",
        "rose plant",
        "snake plant"
    ] = Field(description="Plant name from the catalogue")

    qty: int = Field(
        description="Number of plants",
        ge=1
    )

    date: str = Field(
        description="Requested order date as stated by customer",
        min_length=1
    )

    with_pot: bool = Field(
        description="True if pots are requested, otherwise False"
    )


# Structured output extractor
extractor = llm.with_structured_output(Order)


# Five messy customer messages
messages = [
    "hey ravi here need 3 money plants fr friday with pots pls",
    "hi im priya want 2 aloe vera tomorrow without pots",
    "suresh here book 4 rose plants for sunday with pots",
    "hello this is anjali need one snake plant on 5 dec no pot",
    "hii kiran here want 5 money plants for monday with pots"
]


for i, message in enumerate(messages, 1):

    print(f"\nTEST CASE {i}")
    print("Customer Message:", message)

    try:
        order = extractor.invoke(
            "Extract only the information given in this message. "
            "Do not invent missing details.\n"
            + message
        )

        print("\nStructured Order:")
        print(order.model_dump_json(indent=4))

        total = CATALOGUE[order.item] * order.qty

        print("Plant Total Price: Rs", total)
        print("Validation: SUCCESS")

    except Exception as e:
        print("Validation or extraction failed:", e)

    print("----------------------------------")
