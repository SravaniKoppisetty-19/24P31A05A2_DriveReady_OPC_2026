# Day 8 – An AI Workforce with a Supervisor

## Overview
This project demonstrates a multi-agent AI workforce designed for Sweet Crumbs Home Bakery.

Instead of using one AI agent for every task, multiple specialized agents work together under the supervision of a Supervisor Agent.

## Agents

- **Marketing Agent:** Helps create marketing content and promotions.
- **Sales Agent:** Handles customer questions and order-related requests.
- **Operations Agent:** Processes approved orders and manages operational tasks.
- **Supervisor Agent:** Understands requests, assigns tasks to the appropriate agents and coordinates their work.

## Architecture

Customer Request → Supervisor Agent → Specialized Agent → Result → Customer

For sensitive operations, the system requests owner approval before proceeding.

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq LLM
- Pydantic

## Project Structure

```text
Day-8/
│
├── README.md
├── tools.py
├── agents.py
├── team.py
└── app.py
```

## Setup and Execution

1. Install the required dependencies:

   `pip install -r requirements.txt`

2. Configure your Groq API key in a `.env` file.

3. Run the application:

   `python app.py`

## Key Concepts Learned

- Multi-Agent Systems
- Supervisor Architecture
- Agent Collaboration
- Tool Calling
- Shared State
- Human-in-the-Loop Approval
- Workflow Management

## Learning Outcome

Learned how multiple specialized AI agents can collaborate under a supervisor to automate real-world business tasks.
