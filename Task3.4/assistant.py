import openai
import os
import subprocess
import sys
import json
import time

openai.api_key = os.getenv('OPENAI_API_KEY')

def generate_code(task, language, errors=""):
    system_prompt = f"You are an expert {language} programmer. Write complete, correct {language} code for the following task. Include comprehensive unit tests. Make sure the code compiles and all tests pass."
    if errors:
        system_prompt += f" The previous attempt failed with these errors: {errors}. Fix them."
    user_prompt = f"Task: {task}"

    response = openai.ChatCompletion.create(
        model="gpt-4",  # Use GPT-4 for better code generation
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=2000,
        temperature=0.1
    )
    code = response.choices[0].message.content
    # Extract code from markdown block if present
    if "```" in code:
        parts = code.split("```")
        for part in parts:
            if part.strip().startswith(language.lower()) or part.strip().startswith(""):
                code = part.replace(f"{language.lower()}", "").strip()
                break
        else:
            code = parts[1].strip() if len(parts) > 1 else code
    return code

def write_code(language, code):
    if language == "Rust":
        os.makedirs("src", exist_ok=True)
        with open("src/lib.rs", "w") as f:
            f.write(code)
        # Create Cargo.toml if not exists
        if not os.path.exists("Cargo.toml"):
            cargo_toml = """[package]
name = "task"
version = "0.1.0"
edition = "2021"

[lib]
name = "task"
path = "src/lib.rs"
"""
            with open("Cargo.toml", "w") as f:
                f.write(cargo_toml)
    elif language == "Python":
        with open("task.py", "w") as f:
            f.write(code)

def run_tests(language):
    try:
        if language == "Rust":
            result = subprocess.run(["cargo", "test"], capture_output=True, text=True, timeout=30)
        elif language == "Python":
            result = subprocess.run(["python", "-m", "pytest", "task.py", "-v"], capture_output=True, text=True, timeout=30)
        success = result.returncode == 0
        output = result.stdout + "\n" + result.stderr
        return success, output
    except subprocess.TimeoutExpired:
        return False, "Test execution timed out"
    except FileNotFoundError:
        return False, f"{language} test runner not found. Please install {'cargo' if language == 'Rust' else 'pytest'}."

def detect_language(task):
    task_lower = task.lower()
    if "rust" in task_lower:
        return "Rust"
    elif "python" in task_lower:
        return "Python"
    else:
        # Default to Python
        return "Python"

def main():
    if len(sys.argv) < 2:
        print("Usage: python assistant.py \"task description\"")
        sys.exit(1)

    task = sys.argv[1]
    language = detect_language(task)
    print(f"🎯 Task: {task}")
    print(f"🔍 Detected language: {language}")
    print("-" * 50)

    errors = ""
    for attempt in range(1, 4):
        print(f"🔄 Attempt {attempt}/3")
        print("🤖 Generating code...")
        code = generate_code(task, language, errors)
        print("💾 Writing code to disk...")
        write_code(language, code)
        print("🧪 Running tests...")
        success, output = run_tests(language)
        print("📄 Test output:")
        print(output)
        print("-" * 30)
        if success:
            print("✅ SUCCESS: All tests passed!")
            metrics_file = '/data/metrics.json'
            try:
                with open(metrics_file, 'r') as f:
                    metrics_list = json.load(f)
            except FileNotFoundError:
                metrics_list = []
            metrics_list.append({
                'task': '3.4',
                'timestamp': time.time(),
                'status': 'success'
            })
            with open(metrics_file, 'w') as f:
                json.dump(metrics_list, f, indent=2)
            return
        else:
            print("❌ FAILED: Tests did not pass.")
            errors = output
            if attempt < 3:
                print("🔧 Retrying with error feedback...")
    print("💥 FINAL FAILURE: Could not generate working code after 3 attempts.")

    metrics_file = '/data/metrics.json'
    try:
        with open(metrics_file, 'r') as f:
            metrics_list = json.load(f)
    except FileNotFoundError:
        metrics_list = []
    metrics_list.append({
        'task': '3.4',
        'timestamp': time.time(),
        'status': 'failure'
    })
    with open(metrics_file, 'w') as f:
        json.dump(metrics_list, f, indent=2)

if __name__ == "__main__":
    main()