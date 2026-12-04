 import os
from dotenv import load_dotenv

from typing import Annotated
from typing_extensions import TypedDict

from langchain_groq import ChatGroq
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import WikipediaQueryRun

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition


class State(TypedDict):
    messages: Annotated[list, add_messages]


def build_graph():

    load_dotenv()

    if not os.getenv("GROQ_API_KEY"):
        raise RuntimeError(
            "Set GROQ_API_KEY in your .env file."
        )

    wiki_wrapper = WikipediaAPIWrapper(
        top_k_results=1,
        doc_content_chars_max=300,
    )

    wiki_tool = WikipediaQueryRun(
        api_wrapper=wiki_wrapper
    )

    tools = [wiki_tool]

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
    )

    llm_with_tools = llm.bind_tools(tools)

    def chatbot(state: State):
        return {
            "messages": [
                llm_with_tools.invoke(state["messages"])
            ]
        }

    builder = StateGraph(State)

    builder.add_node("chatbot", chatbot)
    builder.add_node("tools", ToolNode(tools=tools))

    builder.add_conditional_edges(
        "chatbot",
        tools_condition
    )

    builder.add_edge("tools", "chatbot")
    builder.add_edge(START, "chatbot")

    return builder.compile()


def main():

    graph = build_graph()

    print(
        "Wikipedia LangGraph chatbot ready. "
        "Type 'exit' to stop."
    )

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        for event in graph.stream(
            {
                "messages": [
                    ("user", question)
                ]
            },
            stream_mode="values",
        ):

            event["messages"][-1].pretty_print()


if __name__ == "__main__":
    main()
