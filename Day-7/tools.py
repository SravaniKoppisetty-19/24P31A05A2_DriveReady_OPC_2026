import csv
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3
)

MENU = {
    "snake plant": 450,
    "money plant": 150,
    "rose plant": 250,
    "tulsi plant": 80,
    "peace lily": 350,
    "areca palm": 550,
    "aloe vera": 120,
    "cactus": 100
}


def save_order(
    order: dict,
    path: str = "data/orders.csv"
) -> None:
    """Append one owner-approved plant order to the CSV file."""

    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)

    is_new = not os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "name",
                "item",
                "qty",
                "date",
                "total"
            ]
        )

        if is_new:
            writer.writeheader()

        writer.writerow(order)
