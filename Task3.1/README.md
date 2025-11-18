# Conversational Chat Application

This application implements a chat loop with a language model, persisting conversation history and logging telemetry.

## Files

- `chat.py`: The main script for the chat application.
- `requirements.txt`: List of Python dependencies.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```
   set OPENAI_BASE_URL=https://aiunifier.wonderfulrock-83cb33fd.australiaeast.azurecontainerapps.io
   set OPENAI_API_KEY=sk-zM2MxgXhXnusmExHx1sKyw
   set MODEL_NAME=Gpt4o
   ```

## Running the Test

To run the acceptance test:

1. Run the application:
   ```
   python chat.py
   ```

2. When prompted with "You: ", type "Hello" and press Enter.

3. The application will stream the assistant's response incrementally and display metrics at the end, such as:
   ```
   [stats] prompt=8 completion=23 cost=$0.000146 latency=623 ms
   ```

## Description of chat.py

The `chat.py` script performs the following:

- Initializes the OpenAI client with the provided base URL and API key.
- Sets up a SQLite database to persist the last 10 messages.
- Uses tiktoken for accurate token counting.
- In the chat loop:
  - Loads the conversation history.
  - Sends the messages to the model for streaming completion.
  - Prints the response tokens incrementally.
  - Saves the new messages to the database.
  - Calculates and displays prompt tokens, completion tokens, total cost (based on GPT-4o pricing: $5/M input tokens, $15/M output tokens), and round-trip latency in milliseconds.