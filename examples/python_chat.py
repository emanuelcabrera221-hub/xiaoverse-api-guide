"""Minimal streaming chat example for XiaoVerse API (OpenAI-compatible).

Usage:
    pip install openai
    export XIAOVERSE_API_KEY="sk-your-api-key"
    python examples/python_chat.py
"""

import os
import sys
from openai import OpenAI


def main() -> None:
    api_key = os.getenv("XIAOVERSE_API_KEY")
    if not api_key:
        print("Error: please set the XIAOVERSE_API_KEY environment variable.", file=sys.stderr)
        sys.exit(1)

    model = os.getenv("XIAOVERSE_MODEL", "gemini-4-hydrogen-low")

    client = OpenAI(
        api_key=api_key,
        base_url="https://www.xiaoverse.com/v1",
    )

    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a concise, helpful assistant."},
            {"role": "user", "content": "你好，请用一句话介绍自己。"},
        ],
        stream=True,
    )

    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
