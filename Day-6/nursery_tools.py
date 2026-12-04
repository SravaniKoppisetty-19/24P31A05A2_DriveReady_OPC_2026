"""Self-contained demo tools for GreenLeaf Plant Nursery."""

from datetime import datetime
from pathlib import Path
import json

from langchain.tools import tool


PRICES = {
    "snake plant": 450,
    "money plant": 150,
    "rose plant": 250,
    "tulsi plant": 80,
    "peace lily": 350,
    "areca palm": 550,
    "aloe vera": 120,
    "cactus": 100,
}


@tool
def get_price(item: str) -> str:
    """Get the listed price for a nursery plant."""

    key = item.lower().strip()

    for name, price in PRICES.items():
        if name in key or key in name:
            return f"{name.title()} costs Rs {price}."

    return "Price not found. Please check with the nursery owner."


@tool
def is_open(day: str = "") -> str:
    """Get GreenLeaf Plant Nursery opening hours."""

    return (
        "Monday-Saturday: 9 am-8 pm; "
        "Sunday: 10 am-6 pm."
    )


@tool
def log_order(
    name: str,
    item: str,
    quantity: int,
    pickup_date: str
) -> str:
    """Record a plant order after collecting all required details."""

    if quantity < 1:
        return "Quantity must be at least 1."

    record = {
        "name": name,
        "item": item,
        "quantity": quantity,
        "pickup_date": pickup_date,
        "created_at": datetime.now().isoformat(
            timespec="seconds"
        ),
    }

    path = Path(__file__).with_name(
        "nursery_orders.jsonl"
    )

    with path.open("a", encoding="utf-8") as file:
        file.write(
            json.dumps(record, ensure_ascii=False) + "\n"
        )

    return (
        f"Order recorded for {name}: "
        f"{quantity} {item}, pickup {pickup_date}."
    )
