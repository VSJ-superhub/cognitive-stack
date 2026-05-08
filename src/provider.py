import asyncio
import os
import subprocess

import openai


async def complete(prompt: str) -> str:
    try:
        return await asyncio.to_thread(_claude_cli, prompt)
    except Exception:
        return await asyncio.to_thread(_deepseek, prompt)


def _claude_cli(prompt: str) -> str:
    result = subprocess.run(
        ["claude", "-p", prompt],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError(f"Claude CLI failed: {result.stderr.strip()}")
    return result.stdout.strip()


def _deepseek(prompt: str) -> str:
    client = openai.OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com/v1",
    )
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content
