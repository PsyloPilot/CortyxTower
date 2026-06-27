# cortyxtower/backends/backend_lmstudio.py

import requests

LMSTUDIO_URL = "http://localhost:1234/v1/chat/completions"
DEFAULT_MODEL = "lmstudio-community/llama-3.1-8b-instruct"


def call_lmstudio(prompt: str, mode: str):
    """
    Ruft ein LM Studio Modell über die OpenAI-kompatible API auf.
    Später: Parameter, Tools, System-Prompts, Streaming.
    """

    payload = {
        "model": DEFAULT_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    try:
        response = requests.post(LMSTUDIO_URL, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        raise RuntimeError(f"LM Studio backend failed: {e}")
