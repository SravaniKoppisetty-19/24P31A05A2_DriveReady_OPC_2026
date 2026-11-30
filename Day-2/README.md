# Day-2: Prompts, Memory and Python for AI Agents

## Drive Ready – AI Agents | OPC Initiative 2026

### Objective

To understand advanced prompting techniques, structured JSON extraction, conversation memory, Python functions, decorators and exception handling by developing an AI-powered chatbot for GreenLeaf Plant Nursery.

## Business Case Study

**GreenLeaf Plant Nursery** is a sample plant-selling business. The AI chatbot assists customers with plant prices, product enquiries, delivery information and order-related questions.

## Technologies Used

- Python
- Groq API
- OpenAI SDK
- GPT-OSS-20B
- JSON
- Visual Studio Code
- GitHub

## Tasks Implemented

### Task 1: System Prompt – With and Without Rules

**File:** `prompt_parts.py`

- Implemented a system prompt using Role, Facts, Rules and Format.
- Compared responses with and without business rules.
- Tested the chatbot using a delivery-related question.
- Explored how rules help reduce unsupported business promises.

### Task 2: Few-shot Prompting

**File:** `few_shot.py`

- Developed a customer message classifier.
- Provided three example input-output pairs.
- Tested the classifier using five new customer messages.
- Classified messages into three categories: order, question and complaint.

### Task 3: JSON Order Extraction

**File:** `json_extraction.py`

- Converted unstructured customer messages into structured JSON.
- Extracted customer name, plant name, quantity, date and pot preference.
- Converted JSON strings into Python dictionaries using `json.loads()`.
- Implemented exception handling for invalid JSON and missing fields.

### Task 4: Memory Trimming

**File:** `memory_trimming.py`

- Implemented conversation history using Python lists.
- Set `MAX_TURNS = 2`.
- Retained recent conversation turns and removed older messages.
- Explored the effect of memory trimming on information recall and token usage.

### Task 5: GreenLeaf Plant Nursery Chatbot

**File:** `nursery_chatbot.py`

Developed an interactive business chatbot with the following features:

- Plant catalogue using Python dictionaries.
- Custom system prompt.
- Conversation memory.
- Price calculation function.
- Functions with type hints and docstrings.
- Function logging using decorators.
- API exception handling.
- Interactive customer conversation.
- English and Telugu language support.

## Sample Business Catalogue

| Plant | Price |
|---|---:|
| Money Plant | Rs. 150 |
| Aloe Vera | Rs. 100 |
| Rose Plant | Rs. 200 |
| Snake Plant | Rs. 250 |

Home delivery is available for orders above Rs. 500 according to the sample business policy.

## Installation

Install the required Python library:

`py -m pip install openai`

## Execution

Run the respective Python files using the following commands:

- `py prompt_parts.py`
- `py few_shot.py`
- `py json_extraction.py`
- `py memory_trimming.py`
- `py nursery_chatbot.py`

Enter a valid Groq API key when prompted.

## Learning Outcomes

- Understanding system, user and assistant roles.
- Designing effective system prompts.
- Implementing few-shot prompting.
- Extracting structured information using JSON.
- Maintaining and trimming conversation history.
- Working with Python dictionaries.
- Implementing functions, type hints and docstrings.
- Understanding Python decorators.
- Handling API errors using try/except.
- Developing an interactive business chatbot.
- Securely handling API keys.

## Conclusion

Day-2 focused on transforming a basic LLM assistant into an interactive business chatbot with structured data extraction, conversation memory, controlled responses and error handling. These concepts provide a foundation for developing AI agents with tools and autonomous capabilities.

## Status

All five Day-2 practical coding exercises completed successfully.

---

**Drive Ready – AI Agents Training | Aditya University**

*Learn. Build. Implement. Grow.*
