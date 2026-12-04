import os
from dotenv import load_dotenv
import chromadb

from langchain.tools import tool
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

from nursery_tools import get_price, is_open, log_order


FAQS = {
    "delivery": (
        "We deliver plants within 5 km of GreenLeaf Nursery. "
        "Delivery is Rs 50 and free for orders above Rs 1000."
    ),

    "payment": (
        "We accept UPI and cash. "
        "Orders above Rs 1000 require a 50% advance payment."
    ),

    "cancellation": (
        "Cancellation is free up to 12 hours before pickup."
    ),

    "watering": (
        "Watering frequency depends on the plant. "
        "Most indoor plants should be watered when the topsoil feels dry."
    ),

    "sunlight": (
        "Snake plants and money plants tolerate indirect light. "
        "Rose plants generally need direct sunlight."
    ),

    "fertilizer": (
        "Organic compost and balanced fertilizers can support plant growth. "
        "Follow the recommended quantity."
    ),

    "repotting": (
        "Most indoor plants need repotting every 1-2 years, "
        "depending on their growth."
    ),

    "soil": (
        "Use well-draining potting soil suitable for the plant variety."
    ),

    "plant_care": (
        "Avoid overwatering, provide suitable sunlight, "
        "and remove dry or damaged leaves."
    ),

    "notice": (
        "Special plant orders should be placed at least 24 hours in advance."
    ),

    "pickup": (
        "Pickup hours are Monday to Saturday 9 am to 8 pm, "
        "and Sunday 10 am to 6 pm."
    ),

    "returns": (
        "Please contact the nursery owner regarding damaged plants "
        "or return requests."
    ),

    "discounts": (
        "Bulk-order discounts require the owner's approval."
    ),
}


def main():

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise SystemExit(
            "Set GROQ_API_KEY in your environment or .env file."
        )

    # In-memory ChromaDB collection
    client = chromadb.Client()

    faq = client.get_or_create_collection(
        name="greenleaf_nursery_faq"
    )

    faq.upsert(
        ids=list(FAQS.keys()),
        documents=list(FAQS.values())
    )

    print(f"{faq.count()} nursery facts stored.")

    @tool
    def search_faq(question: str) -> str:
        """Search nursery policies and FAQs about delivery,
        payment, watering, sunlight, fertilizer, soil and plant care."""

        results = faq.query(
            query_texts=[question],
            n_results=3
        )

        docs = (results.get("documents") or [[]])[0]

        return (
            "\n".join(docs)
            if docs
            else "No matching nursery policy was found."
        )

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    system_prompt = """
ROLE:
You are the friendly customer assistant for GreenLeaf Plant Nursery.

RULES:
1. Use get_price for plant prices.
2. Use is_open for nursery opening hours.
3. For policy questions, use search_faq.
4. Never invent prices or nursery policies.
5. If an answer is missing, say:
   "I'll check with the nursery owner."
6. Before log_order, collect:
   customer name, plant name, quantity and pickup date.
7. Do not record an order until all required details are available.

FORMAT:
Keep responses under 60 words.
Be friendly and professional.
Respond in English or Telugu according to the customer.
"""

    agent = create_agent(
        model=llm,
        tools=[
            get_price,
            is_open,
            log_order,
            search_faq
        ],
        system_prompt=system_prompt,
        checkpointer=InMemorySaver(),
    )

    def chat(thread_id: str, message: str) -> str:

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            },
            config
        )

        return result["messages"][-1].content

    print(
        "\nGreenLeaf Nursery Assistant ready. "
        "Use /switch NAME to change conversation; /exit to stop."
    )

    thread_id = "customer-1"

    while True:

        message = input(
            f"({thread_id}) You: "
        ).strip()

        if message.lower() == "/exit":
            break

        if message.startswith("/switch "):
            thread_id = (
                message.split(" ", 1)[1].strip()
                or "customer-1"
            )
            continue

        if message:

            try:
                print(
                    "Assistant:",
                    chat(thread_id, message)
                )

            except Exception as exc:
                print("Agent error:", exc)


if __name__ == "__main__":
    main()
