"""
Multi-turn ChatGPT client using the OpenAI Python SDK (v1.x).

Usage:
    export OPENAI_API_KEY="your-key"
    python simple_chat.py
"""

import os
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

SYSTEM_PROMPT = "You are a helpful assistant."
MODEL = "gpt-4o-mini"


def chat(history: list[dict], user_message: str) -> str:
    """Append user message, call the API, return the assistant reply."""
    history.append({"role": "user", "content": user_message})
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + history,
    )
    reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": reply})
    return reply


def main() -> None:
    print(f"ChatGPT ({MODEL}) — 'quit' to exit\n")
    history: list[dict] = []
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if user_input.lower() in {"quit", "exit"}:
            print("Bye!")
            break
        if not user_input:
            continue
        reply = chat(history, user_input)
        print(f"Assistant: {reply}\n")


if __name__ == "__main__":
    main()
