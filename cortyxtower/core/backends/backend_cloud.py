# cortyxtower/backends/backend_cloud.py

import os
import requests

CLOUD_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "anthropic/claude-3.5-sonnet"


def call_cloud(prompt: str, mode: str):
    """
    Ruft ein Cloud-Modell über eine OpenAI-kompatible API auf.
    Später: Modellwahl, Kostenkontrolle, Retry, Tool-Use.
    """

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("Missing OPENROUTER_API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "HTTP-Referer": "https://github.com/psylo/CortyxTower",
        "X-Title": "CortyxTower"
    }

    payload = {
        "model": DEFAULT_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(CLOUD_URL, json=payload, headers=headers, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        raise RuntimeError(f"Cloud backend failed: {e}")
