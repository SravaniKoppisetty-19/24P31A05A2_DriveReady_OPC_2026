
# 🌱 GreenLeaf Plant Nursery – AI-Powered Customer Assistant

## 📌 Project Overview

GreenLeaf Plant Nursery is an AI-powered plant nursery assistant built using **LangChain, Groq LLM, and Pydantic**.

This project demonstrates two important AI capabilities:

1. **AI Agent with Tools:** Answers customer queries about plant prices and catalogue availability using custom tools.
2. **Structured Output Extraction:** Extracts customer order details from unstructured messages and converts them into structured JSON using Pydantic validation.

The application uses the `openai/gpt-oss-20b` model through Groq.

---

## 🚀 Technologies Used

- Python
- LangChain
- LangChain Groq
- Groq LLM API
- Pydantic
- Structured Output
- Custom LangChain Tools

---

## 📂 Project Structure

```text
GreenLeaf-Plant-Nursery/
│
├── plant_nursery_agent.py
├── structured_order_extractor.py
└── README.md
```

### 1. Plant Nursery AI Agent

**File:** `plant_nursery_agent.py`

This program creates an interactive AI customer assistant for GreenLeaf Plant Nursery.

#### Features

- Answers customer questions about plant prices.
- Checks whether plants are listed in the catalogue.
- Calculates total prices based on quantity.
- Supports English and Telugu conversations.
- Uses custom LangChain tools.
- Provides home delivery information for orders above Rs 500.
- Uses a system prompt to control assistant behaviour.

#### Available Tools

| Tool | Description |
|---|---|
| `get_price` | Calculates the total price of plants. |
| `is_available` | Checks whether a plant is listed in the catalogue. |

#### Plant Catalogue

| Plant Name | Price |
|---|---:|
| Money Plant | Rs 150 |
| Aloe Vera | Rs 100 |
| Rose Plant | Rs 200 |
| Snake Plant | Rs 250 |

#### Example Interaction

```text
Welcome to GreenLeaf Plant Nursery AI Agent!

You: What is the price of 3 money plants?

Bot: 3 x money plant = Rs 450

You: Is aloe vera available?

Bot: Aloe vera is listed in our catalogue.

You: Do you provide home delivery?

Bot: Yes! Home delivery is available for orders above Rs 500.
```

---

### 2. Structured Order Extraction

**File:** `structured_order_extractor.py`

This program extracts structured customer order information from informal or unstructured messages using an LLM.

It uses **Pydantic BaseModel** to define the expected order structure and validate the extracted information.

#### Features

- Extracts customer names.
- Identifies plant names from the catalogue.
- Extracts order quantities.
- Identifies requested order dates.
- Detects whether the customer wants pots.
- Converts customer messages into structured JSON.
- Validates extracted data using Pydantic.
- Calculates the total plant price.

#### Pydantic Order Schema

The `Order` class defines the following fields:

| Field | Data Type | Description |
|---|---|---|
| `name` | String | Customer name |
| `item` | Literal | Plant name from the catalogue |
| `qty` | Integer | Number of plants |
| `date` | String | Requested order date |
| `with_pot` | Boolean | Whether pots are requested |

#### Example Customer Message

```text
hey ravi here need 3 money plants fr friday with pots pls
```

#### Expected Structured Output

```json
{
    "name": "ravi",
    "item": "money plant",
    "qty": 3,
    "date": "friday",
    "with_pot": true
}
```

#### Price Calculation

```text
Plant Total Price: Rs 450
Validation: SUCCESS
```

The program tests five different customer messages and displays the extracted order information.

---

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd GreenLeaf-Plant-Nursery
```

### Step 3: Install Required Libraries

```bash
pip install langchain langchain-groq pydantic
```

### Step 4: Configure Groq API Key

Create a Groq API key from:

https://console.groq.com/keys

Both Python programs request the API key securely using:

```python
from getpass import getpass

os.environ["GROQ_API_KEY"] = getpass(
    "Enter Groq API Key: "
).strip()
```

Enter your API key when prompted.

**Important:** Never upload your API key to GitHub.

---

## ▶️ How to Run the Project

### Run the AI Agent

```bash
python plant_nursery_agent.py
```

The program starts an interactive conversation with the customer.

To stop the program, type:

```text
exit
```

### Run the Structured Order Extractor

```bash
python structured_order_extractor.py
```

The program processes five predefined customer messages and displays their structured order details.

---

## 🧠 Key Concepts Demonstrated

### 1. LangChain Agents

Creates an AI agent that can understand customer queries and decide when to use available tools.

### 2. Custom Tools

Uses the `@tool` decorator to convert Python functions into tools that an AI agent can call.

### 3. System Prompts

Defines the AI assistant's role, rules, responsibilities, and response format.

### 4. Structured Output

Uses:

```python
extractor = llm.with_structured_output(Order)
```

This converts unstructured natural language into structured Pydantic objects.

### 5. Pydantic Validation

Uses `BaseModel`, `Field`, and `Literal` to validate extracted customer information.

### 6. LLM-Based Information Extraction

Demonstrates how an LLM can understand informal customer messages and extract relevant information.

---

## 🔮 Future Improvements

- Add a database to store customer orders.
- Implement real-time inventory management.
- Add plant pot pricing.
- Generate complete invoices.
- Integrate WhatsApp customer support.
- Add order confirmation and tracking.
- Implement actual delivery scheduling.
- Build a web-based customer interface.

---

## 🎯 Project Objective

The main objective of this project is to understand and implement practical applications of Large Language Models using LangChain.

It demonstrates the difference between:

- **AI Agents with Tools:** Allowing an LLM to interact with external functions and perform tasks.
- **Structured Output Extraction:** Converting natural language into validated, structured data.

---

## 👩‍💻 Author

**GreenLeaf Plant Nursery – AI Assistant Project**

Built using Python, LangChain, Groq, and Pydantic.

---

## 📄 License

This project is intended for educational and learning purposes.
