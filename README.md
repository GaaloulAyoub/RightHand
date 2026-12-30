# RightHand

A concise AI assistant in your terminal, powered by a Qwen model through the Groq API. It can use tools to get your machine’s local time and operating system.

> The app runs on your computer, but the model runs on Groq’s servers. You need an internet connection, and your messages and tool results are sent to Groq.

## Features

- Multi-turn chat that remembers the conversation until you quit
- Tool calling:
  - `get_time`: local date and time (`DD/MM/YYYY HH:MM`)
  - `get_os`: operating system (`Windows`, `Linux`, or `Darwin` for macOS)
- Limit of 5 model calls per question, to prevent endless tool loops
- Error message on API failures, without closing the chat

## Requirements

- Python 3.8 or later
- A [Groq API key](https://console.groq.com/keys)

## Installation

1. Clone the repository and open the project folder:

   ```bash
   git clone https://github.com/GaaloulAyoub/RightHand
   cd RightHand
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Linux / macOS
   .venv\Scripts\activate         # Windows
   ```

3. Install the dependencies:

   ```bash
   pip install openai python-dotenv
   ```

4. Create a `.env` file in the project folder:

   ```env
   GROQ_API_KEY=your_api_key_here
   ```

   Add `.env` to your `.gitignore` so your key is never committed.

## Usage

```bash
python main.py
```

Type your question after `Me >`. Type `exit` or `quit` to stop.

```text
Me > What time is it?
RightHand >  It is 14:30 on 30/12/2026.
Me > Which OS am I using?
RightHand >  You are using Linux.
```

## How it works

1. Your question is sent to the model with the list of available tools.
2. If the model requests a tool, the app runs the matching Python function.
3. The result is sent back to the model.
4. The model writes the final answer.

## Configuration

To change the model, edit `MODEL` in `main.py`:

```python
MODEL = "qwen/qwen3.8-27b"
```

## Adding a tool

1. Write a Python function that returns a string.
2. Describe it in `TOOLS`.
3. Register it in `FUNCTIONS`.

The current code calls tools without arguments. For a tool with parameters, you also need to parse `call.function.arguments` and pass the values to the function.
