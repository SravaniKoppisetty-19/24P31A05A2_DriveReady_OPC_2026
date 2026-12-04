Day-7: VS Code, Agent Hand-offs and Owner Approval
Project: GreenLeaf Plant Nursery AI Workforce
Overview
This project demonstrates how to build a multi-step AI workflow using LangGraph, Groq and human-in-the-loop approval.

The system separates customer interaction from order processing. A plant order is saved only after the nursery owner approves it.

Main Concepts
Moving from Google Colab to VS Code.
Creating a Python virtual environment.
Managing API keys using .env.
Using .gitignore to protect secrets.
Splitting work into separate agent roles.
Passing information through shared graph state.
Using checkpoints.
Pausing and resuming workflows with interrupt().
Implementing owner approval before saving orders.
Project Structure
greenleaf-nursery/

app.py
graph.py
tools.py
requirements.txt
.env
.gitignore
data/
tests/
Agent Roles
Sales & Support

Receives the customer's plant order.
Extracts customer name, plant, quantity and pickup date.
Calculates the order total.
Prepares a draft order.
Owner Approval

Displays the draft order.
Waits for the owner's yes/no decision.
Pauses the graph until a decision is received.
Operations

Saves the order only after approval.
Confirms the order to the customer.
Plant Catalogue
Plant	Price
Snake Plant	Rs 450
Money Plant	Rs 150
Rose Plant	Rs 250
Tulsi Plant	Rs 80
Peace Lily	Rs 350
Areca Palm	Rs 550
Aloe Vera	Rs 120
Cactus	Rs 100
Setup
Create a virtual environment:

python -m venv .venv

Activate it and install dependencies:

pip install -r requirements.txt

Add your Groq API key to .env.

Run
python app.py

Order Storage
Approved plant orders are stored in:

data/orders.csv

Rejected orders are not saved.

Learning Outcomes
Building LangGraph workflows.
Creating structured order models with Pydantic.
Passing data through shared state.
Using checkpointers.
Implementing interrupt and resume.
Building human-in-the-loop approval.
Separating Sales & Support and Operations.
