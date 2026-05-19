import openai
import os
import json
import time
import csv
from dotenv import load_dotenv

load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ─── Models to test ───────────────────────────────────────
MODELS = [
    "gpt-5.5",
    "gpt-5.4",
    "gpt-5.4-mini"
]

# ─── Prompt files ─────────────────────────────────────────
PROMPTS = [
    "prompt_01_zeroshot",
    "prompt_02_zeroshot_format",
    "prompt_03_oneshot",
    "prompt_04_fewshot",
    "prompt_05_cot",
    "prompt_06_system_persona",
    "prompt_07_role",
    "prompt_08_role_fewshot",
    "prompt_09_system_cot",
    "prompt_10_optimised",
]

# ─── Run all 30 calls ─────────────────────────────────────
results = []

for prompt_name in PROMPTS:
    with open(f"prompts/{prompt_name}.txt", "r") as f:
        prompt_text = f.read()

    for model in MODELS:
        print(f"\n Running: {prompt_name} × {model}")

        try:
            start_time = time.time()

            params = {
                "model": model,
                "messages": [{"role": "user", "content": prompt_text}],
                "max_completion_tokens": 2000 if model == "gpt-5.5" else 500
            }

            if model != "gpt-5.5":
                params["temperature"] = 0

            response = client.chat.completions.create(**params)

            end_time = time.time()
            latency = round(end_time - start_time, 2)

            output_text = response.choices[0].message.content
            prompt_tokens = response.usage.prompt_tokens
            completion_tokens = response.usage.completion_tokens

            output_data = {
                "prompt": prompt_name,
                "model": model,
                "output": output_text,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "latency_seconds": latency
            }

            output_filename = f"outputs/{prompt_name}_{model.replace('.', '_')}.json"
            with open(output_filename, "w") as f:
                json.dump(output_data, f, indent=2)

            print(f"✅ Done | Tokens: {prompt_tokens}+{completion_tokens} | Latency: {latency}s")

            results.append({
                "prompt": prompt_name,
                "model": model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "latency_seconds": latency
            })

        except Exception as e:
            print(f"❌ Error: {e}")
            results.append({
                "prompt": prompt_name,
                "model": model,
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "latency_seconds": 0
            })

# ─── Save token log to scores.csv ─────────────────────────
with open("scores.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "prompt", "model", "prompt_tokens",
        "completion_tokens", "latency_seconds",
        "task_completion", "output_format",
        "factual_accuracy", "instruction_following",
        "conciseness"
    ])
    writer.writeheader()
    for row in results:
        row["task_completion"] = ""
        row["output_format"] = ""
        row["factual_accuracy"] = ""
        row["instruction_following"] = ""
        row["conciseness"] = ""
        writer.writerow(row)

print("\n✅ All 30 runs complete!")
print("📁 Outputs saved in /outputs folder")
print("📊 scores.csv created — open it and fill in your scores (1-5)!")