3. README.md
This is important because it explains your project to reviewers and mentors.

# Day 9 - Capstone: Your Team Meets the Real World

An AI-powered multi-agent bakery assistant integrated with Telegram, Google Sheets and Gmail.

## Overview

Day 9 extends the AI workforce developed in Day 8 by connecting it to real-world applications.

The system allows customers to interact with an AI bakery assistant through Telegram, while the bakery owner can approve or decline orders directly from their phone.

## Features

- Telegram bot for customer interaction
- Multi-agent AI workforce using LangGraph
- Asynchronous request handling using async and await
- Owner approval through Telegram inline buttons
- Google Sheets integration for order storage
- Gmail integration for invoice notifications
- CSV fallback when Google Sheets is unavailable
- Logging and error handling

## Architecture

Customer / Owner
       |
       v
    Telegram
       |
       v
     bot.py
       |
       v
  Day 8 AI Team
       |
       v
   Operations
    /      \
   v        v
Google    Gmail
Sheets    Invoice

## Technologies Used

- Python
- LangGraph
- Telegram Bot API
- Google Sheets API
- Gmail SMTP
- gspread
- python-telegram-bot
- python-dotenv

## Project Structure

```text
Day-9-Capstone/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── bot.py
├── tools.py
├── agents.py
├── team.py
└── data/
    └── .gitk
