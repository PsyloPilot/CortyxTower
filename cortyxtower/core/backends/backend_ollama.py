# cortyxtower/backends/backend_ollama.py

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3.1:8b"


def call_ollama(prompt: str, mode: str):
    """
    Ruft ein lokales Ollama-Modell auf.
    Später: Modellwahl, Parameter, Streaming, Tools.
    """

    payload = {
        "model": DEFAULT_MODEL,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data.get("response", "")
    except Exception as e:
        raise RuntimeError(f"Ollama backend failed: {e}")
