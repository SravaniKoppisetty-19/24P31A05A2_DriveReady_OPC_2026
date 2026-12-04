Day-6: Workflows, Planning and LangGraph
Project: GreenLeaf Plant Nursery Customer Support Agent
Overview
This project demonstrates LangGraph workflows, Wikipedia tool integration, intent classification, and AI-powered customer support.

Tasks
LangGraph Wikipedia Chatbot

Build a chatbot using LangGraph.
Integrate Wikipedia search.
Connect tools with the Groq LLM.
Implement conditional tool execution.
GreenLeaf Nursery Router

Classify customer messages into order, FAQ and other.
Build separate FAQ and order agents.
Retrieve nursery information using ChromaDB.
Check plant prices using tools.
Check nursery opening hours.
Record plant orders in JSONL.
Technologies
Python
LangGraph
LangChain
Groq API
ChromaDB
Wikipedia API
Pydantic
Setup
Install dependencies:

pip install -r requirements.txt

Configure GROQ_API_KEY in your .env file.

Run
python task1_langgraph_wikipedia_chatbot.py

python task2_greenleaf_nursery_router.py

Business
GreenLeaf Plant Nursery

Services:

Plant price enquiries.
Plant orders.
Delivery information.
Watering guidance.
Sunlight requirements.
Fertilizer information.
Plant-care FAQs.
Order Storage
Customer orders are stored in:

nursery_orders.jsonl

Learning Outcomes
Understanding LangGraph.
Building conditional workflows.
Implementing intent classification.
Integrating multiple AI agents.
Using external tools.
Building customer support systems.
