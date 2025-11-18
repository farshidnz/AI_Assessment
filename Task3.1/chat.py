import os
import sqlite3
import time
import tiktoken
import json
from openai import OpenAI

# Environment variables
OPENAI_BASE_URL = os.environ.get("OPENAI_BASE_URL")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
MODEL_NAME = os.environ.get("MODEL_NAME", "gpt-4o")

# Initialize OpenAI client
client = OpenAI(base_url=OPENAI_BASE_URL, api_key=OPENAI_API_KEY)

encoding = tiktoken.encoding_for_model(MODEL_NAME)

conn = sqlite3.connect("chat.db")
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    role TEXT,
    content TEXT
)''')
conn.commit()

def save_message(role, content):
    cursor.execute("INSERT INTO messages (role, content) VALUES (?, ?)", (role, content))
    conn.commit()

def get_last_n_messages(n=10):
    cursor.execute("SELECT role, content FROM messages ORDER BY id DESC LIMIT ?", (n,))
    rows = cursor.fetchall()
    return [{"role": r, "content": c} for r, c in reversed(rows)]

def count_tokens(text):
    return len(encoding.encode(text))

def calculate_cost(prompt_tokens, completion_tokens):
    input_cost = (prompt_tokens / 1_000_000) * 5
    output_cost = (completion_tokens / 1_000_000) * 15
    return input_cost + output_cost

def chat_loop():
    print("Chat with the assistant. Type your message or press Enter to exit.")
    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                break

            messages = get_last_n_messages(10)
            messages.append({"role": "user", "content": user_input})

            start_time = time.time()

            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
                stream=True
            )

            full_response = ""
            print("Assistant: ", end="", flush=True)
            for chunk in response:
                if chunk.choices[0].delta.content:
                    token = chunk.choices[0].delta.content
                    print(token, end="", flush=True)
                    full_response += token
            print() 

            save_message("user", user_input)
            save_message("assistant", full_response)

            prompt_tokens = sum(count_tokens(msg["content"]) for msg in messages)
            completion_tokens = count_tokens(full_response)
            cost = calculate_cost(prompt_tokens, completion_tokens)
            latency = (time.time() - start_time) * 1000  # in ms

            print(f"[stats] prompt={prompt_tokens} completion={completion_tokens} cost=${cost:.6f} latency={latency:.0f} ms")

            metrics_file = '/data/metrics.json'
            try:
                with open(metrics_file, 'r') as f:
                    metrics_list = json.load(f)
            except FileNotFoundError:
                metrics_list = []
            metrics_list.append({
                'task': '3.1',
                'timestamp': time.time(),
                'latency_ms': latency,
                'cost_usd': cost
            })
            with open(metrics_file, 'w') as f:
                json.dump(metrics_list, f, indent=2)

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    chat_loop()
    conn.close()