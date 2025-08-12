# ChatGPT Command-Line Chatbot

A simple Python command-line chatbot using the OpenAI API. This script allows you to chat interactively with GPT models such as `gpt-4o-mini` directly in your terminal.

## Features

- Interactive chat loop in the terminal
- Uses OpenAI's latest Chat Completions API
- Configurable model
- Stops on `exit`, `quit`, or `bye`

## Prerequisites

- Python 3.8+
- An OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- The `openai` Python package

## Installation

1. Clone the repository
```bash
git clone https://github.com/yourusername/chatgpt-cli-bot.git
cd chatgpt-cli-bot

bash

pip install openai
Set your API key

macOS / Linux
bash

export OPENAI_API_KEY="your_api_key_here"
Windows (PowerShell)
powershell

$env:OPENAI_API_KEY="your_api_key_here"
Windows (Command Prompt)

set OPENAI_API_KEY=your_api_key_here
(You can also set this permanently in your system's environment variables.)

Usage
Run the chatbot:

bash
python main.py
Example session:


Example
You: Hello!
ChatBot: Hi there! How can I help you today?
You: Tell me a joke.
ChatBot: Why did the computer go to the doctor? It caught a virus.
You: bye
Exiting chat.

Configuration
To change the GPT model, edit this line in main.py:
model="gpt-4o-mini"