# Day-3: Your First AI Agent and LangChain

## Drive Ready – AI Agents | OPC Initiative 2026

### Objective

To understand AI agents, agent architecture, the agent loop and LangChain fundamentals by developing and evaluating an AI-powered business assistant for GreenLeaf Plant Nursery.

## Business Case Study

**GreenLeaf Plant Nursery** is a sample plant-selling business. The assistant helps customers with plant prices, product enquiries, order requests and delivery-related questions.

## Technologies Used

- Python
- LangChain
- LangChain Groq
- Groq API
- GPT-OSS-20B
- CSV
- Visual Studio Code
- GitHub

## Concepts Covered

- Chatbot vs AI Agent
- Four components of an AI agent
- Agent Loop: Think, Act, Observe and Repeat
- Traditional Software, Generative AI and Agentic AI
- LangChain fundamentals
- Prompt templates and output parsers
- Conversation memory
- Automated testing
- Prompt improvement
- Temperature variation

## Tasks Implemented

### Task 1: Business Assistant Using LangChain

**File:** `langchain_assistant.py`

- Developed a business-specific assistant using LangChain.
- Configured the Groq LLM using ChatGroq.
- Created a custom system prompt with Role, Facts, Rules and Format.
- Implemented ChatPromptTemplate and MessagesPlaceholder.
- Used StrOutputParser to generate text responses.
- Maintained conversation history.
- Implemented an interactive customer conversation.

### Task 2: Automated Testing

**Files:** `tests.csv`, `run_tests.py`

- Created 10 customer test cases.
- Defined expected keywords using the `must_include` column.
- Implemented automated PASS/FAIL evaluation.
- Calculated the overall pass rate.
- Evaluated the assistant's responses using business-specific requirements.

**Pass Rate = (Passed Tests / Total Tests) × 100**

### Task 3: Prompt Improvement

**File:** `prompt_improvement.py`

- Tested the original system prompt.
- Improved one instruction related to total price calculation.
- Executed the same test cases using both prompts.
- Compared original and improved pass rates.
- Explored the impact of prompt modifications on assistant reliability.

### Task 4: Temperature Switching

**File:** `temperature_switch.py`

- Changed the model temperature to 1.0.
- Executed all 10 test cases twice.
- Compared the pass rates of both runs.
- Explored response variability and consistency at higher temperatures.

### Task 5: Agent or Not?

**File:** `agent_or_not.md`

Identified and classified three business tasks based on their implementation requirements.

| Business Task | Category |
|---|---|
| Plant price calculation | Plain Code |
| Promotional content generation | One LLM Call |
| Customer order processing | AI Agent |

This exercise helped identify when an AI agent is required and when simpler solutions are sufficient.

## Business Catalogue

| Plant | Price |
|---|---:|
| Money Plant | Rs. 150 |
| Aloe Vera | Rs. 100 |
| Rose Plant | Rs. 200 |
| Snake Plant | Rs. 250 |

**Business Policy:** Home delivery is available for orders above Rs. 500.

## Assistant Architecture

Customer Query → ChatPromptTemplate → ChatGroq LLM → StrOutputParser → Final Response

Conversation history is included in the prompt to maintain conversational context.

## Installation

Install the required libraries:

`py -m pip install langchain langchain-groq`

## Execution

Run the respective Python files:

- `py langchain_assistant.py`
- `py run_tests.py`
- `py prompt_improvement.py`
- `py temperature_switch.py`

Enter a valid Groq API key when prompted.

Ensure that `tests.csv` is available in the same directory as the testing programs.

## Security

- API keys are collected securely using getpass.
- API keys are not hardcoded in source files.
- Sensitive credentials are not uploaded to GitHub.

## Learning Outcomes

- Understanding the difference between chatbots and AI agents.
- Understanding the components and working of an AI agent.
- Developing LLM applications using LangChain.
- Implementing reusable prompt templates.
- Maintaining conversation history.
- Performing automated keyword-based testing.
- Evaluating assistant performance using pass rates.
- Improving system prompts through experimentation.
- Understanding the impact of temperature on LLM responses.
- Selecting appropriate solutions for different business tasks.

## Conclusion

Day-3 focused on rebuilding a business chatbot using LangChain and evaluating its responses through automated testing, prompt improvement and temperature experimentation.

These concepts provide a foundation for developing tool-enabled AI agents capable of performing business-related actions.

The current assistant generates responses but does not yet autonomously execute business tools.

## Status

All five assigned Day-3 exercises completed.

---

**Drive Ready – AI Agents Training | Aditya University**

*Learn. Build. Implement. Grow.*
