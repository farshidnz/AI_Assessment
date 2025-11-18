# Task 3.4 Self-Healing Code Assistant

## Overview
A self-healing code generation system that accepts natural-language coding tasks, generates code via LLM, tests it, and iteratively fixes errors until success or 3 attempts elapse.

## Features
- **Natural Language Input**: Describe coding tasks in plain English
- **Multi-Language Support**: Rust (cargo test) and Python (pytest)
- **Self-Healing Loop**: Retries with error feedback up to 3 times
- **Progress Streaming**: Real-time console output of generation, testing, and results
- **Automatic File Management**: Creates appropriate project structure

## Usage
```bash
python assistant.py "write quicksort in Rust"
```

## Requirements
- `OPENAI_API_KEY` environment variable
- For Rust tasks: `cargo` installed
- For Python tasks: `pytest` installed
- Dependencies: `pip install -r requirements.txt`

## Example Output
```
🎯 Task: write quicksort in Rust
🔍 Detected language: Rust
--------------------------------------------------
🔄 Attempt 1/3
🤖 Generating code...
💾 Writing code to disk...
🧪 Running tests...
📄 Test output:
...
✅ SUCCESS: All tests passed!
```

## Files
- `assistant.py`: Main self-healing script
- `requirements.txt`: Python dependencies