# Day-1: AI-Powered Green Leaf Nursery Assistant

## Objective

To develop an AI-powered Green Leaf Nursery Assistant using LangChain and Groq API to help customers with plant-related queries, gardening tips, plant care instructions, and nursery information. Also, explore prompt injection detection to improve AI security.

## Technologies Used

- Python
- LangChain
- Groq API
- GPT-OSS-120B
- Llama Prompt Guard 2

## Implementation

- Configured the Groq API securely.
- Created a system prompt for a Green Leaf Nursery Assistant.
- Designed the assistant to answer customer queries about plants, gardening, watering, sunlight, fertilizers, and plant care.
- Generated responses to customer queries using the Groq API.
- Tested prompt injection detection using Llama Prompt Guard 2.

## Installation

`py -m pip install langchain-groq groq`

## Execution

`py task.py`

Enter your Groq API key when prompted.

## Results

- Successfully generated AI-powered responses for Green Leaf Nursery customer queries.
- The assistant provided helpful information about plants and gardening.
- Prompt injection detection score: 0.9988957643508911 (99.89%).

## Learning Outcomes

- Prompt engineering
- LLM integration using LangChain and Groq API
- System and user prompts
- Building an AI-powered nursery assistant
- Plant-related customer query handling
- Prompt injection detection
- Secure API key handling

## Status

Successfully implemented and executed.
