import os
from dotenv import load_dotenv

from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field

from langchain_groq import ChatGroq
from langchain.agents import create_agent

from langgraph.graph import StateGraph, START, END

from nursery_tools import get_price, is_open, log_order


class NurseryState(TypedDict):
    message: str
    intent: str
    reply: str


class Intent(BaseModel):

    intent: Literal["order", "faq", "other"] = Field(
        description=(
            "order = wants to buy or reserve plants; "
            "faq = asks about prices, timings or nursery policies; "
            "other = greetings or unrelated requests"
        )
    )


def build_graph():

    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError(
            "Set GROQ_API_KEY in your .env file."
        )

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    classifier = llm.with_structured_output(Intent)

    # ChromaDB FAQ collection
    import chromadb

    faq_client = chromadb.Client()

    faq = faq_client.get_or_create_collection(
        name="greenleaf_nursery_faq"
    )

    faq_data = {

        "delivery": (
            "We deliver plants within 5 km. "
            "Delivery is Rs 50 and free above Rs 1000."
        ),

        "payment": (
            "We accept UPI and cash. "
            "Orders above Rs 1000 need a 50% advance."
        ),

        "watering": (
            "Water indoor plants when the topsoil feels dry. "
            "Avoid overwatering."
        ),

        "sunlight": (
            "Snake plants and money plants tolerate indirect light. "
            "Rose plants generally need direct sunlight."
        ),

        "fertilizer": (
            "Organic compost and balanced fertilizers "
            "can support plant growth."
        ),

        "soil": (
            "Use well-draining soil suitable for the plant variety."
        ),

        "repotting": (
            "Most indoor plants need repotting every 1-2 years."
        ),

        "plant_care": (
            "Provide suitable sunlight, avoid overwatering, "
            "and remove damaged leaves."
        ),

        "returns": (
            "Contact the nursery owner regarding damaged plants "
            "or return requests."
        ),
    }

    faq.upsert(
        ids=list(faq_data.keys()),
        documents=list(faq_data.values())
    )

    from langchain.tools import tool

    @tool
    def search_faq(question: str) -> str:
        """Search GreenLeaf Nursery policies and FAQs."""

        result = faq.query(
            query_texts=[question],
            n_results=3
        )

        docs = (
            result.get("documents") or [[]]
        )[0]

        return (
            "\n".join(docs)
            if docs
            else "No matching policy found."
        )

    FAQ_PROMPT = """
You answer customer questions for GreenLeaf Plant Nursery.

Use get_price for plant prices.
Use is_open for opening hours.
Use search_faq for nursery policies.

Never guess prices or policies.

If an answer is unavailable, say:
"I'll check with the nursery owner."

Keep responses under 50 words.
"""

    ORDER_PROMPT = """
You take plant orders for GreenLeaf Plant Nursery.

Use get_price to check plant prices.

Before calling log_order, collect:
1. Customer name
2. Plant name
3. Quantity
4. Pickup date

Ask for any missing details.

Never create an order with incomplete information.

After saving the order, confirm the details.

Keep responses under 60 words.
"""

    faq_agent = create_agent(
        model=llm,
        tools=[
            search_faq,
            get_price,
            is_open
        ],
        system_prompt=FAQ_PROMPT,
    )

    order_agent = create_agent(
        model=llm,
        tools=[
            get_price,
            log_order
        ],
        system_prompt=ORDER_PROMPT,
    )

    def classify(state: NurseryState) -> dict:

        return {
            "intent": classifier.invoke(
                state["message"]
            ).intent
        }

    def ask_agent(agent, message: str) -> str:

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            }
        )

        return result["messages"][-1].content

    def answer_faq(state: NurseryState) -> dict:

        return {
            "reply": ask_agent(
                faq_agent,
                state["message"]
            )
        }

    def take_order(state: NurseryState) -> dict:

        return {
            "reply": ask_agent(
                order_agent,
                state["message"]
            )
        }

    def other(state: NurseryState) -> dict:

        return {
            "reply": (
                "Hello from GreenLeaf Plant Nursery! "
                "I can help you with plants, prices, "
                "orders and plant-care information."
            )
        }

    def route(state: NurseryState) -> str:
        return state["intent"]

    builder = StateGraph(NurseryState)

    builder.add_node("classify", classify)
    builder.add_node("faq", answer_faq)
    builder.add_node("order", take_order)
    builder.add_node("other", other)

    builder.add_edge(START, "classify")

    builder.add_conditional_edges(
        "classify",
        route,
        {
            "order": "order",
            "faq": "faq",
            "other": "other",
        },
    )

    builder.add_edge("faq", END)
    builder.add_edge("order", END)
    builder.add_edge("other", END)

    return builder.compile()


def main():

    graph = build_graph()

    print(
        "GreenLeaf Nursery router ready. "
        "Type 'exit' to stop."
    )

    while True:

        message = input(
            "\nCustomer: "
        ).strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        final_state = None

        for state in graph.stream(
            {
                "message": message
            },
            stream_mode="values"
        ):

            final_state = state
            print("Graph state:", state)

        if final_state is not None:

            print(
                "Assistant:",
                final_state["reply"]
            )


if __name__ == "__main__":
    main()
