import os
import requests
from typing import Any, Dict, List
from .base_backend import BaseBackend
from cortyxtower.core.registry.model_registry_openrouter import OpenRouterModelRegistry

from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).resolve().parents[3] / ".env"
load_dotenv(env_path)



class OpenRouterBackend(BaseBackend):
    """
    OpenRouter backend for CortyxTower.
    Uses OpenAI-compatible chat completions API.
    """

    name: str = "openrouter"
    label: str = "OpenRouter (Cloud)"
    supports_chat: bool = True
    supports_embeddings: bool = False
    supports_tools: bool = False

    API_URL = "https://openrouter.ai/api/v1/chat/completions"
    DEFAULT_MODEL = "meta-llama/llama-3-8b-instruct"  # free

    def __init__(self):
        super().__init__()
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.available = bool(self.api_key)
        self.registry = OpenRouterModelRegistry()
        self.model = self.registry.get_best_free_model()

    def _build_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://cortyxtower.local",  # optional, but recommended
            "X-Title": "CortyxTower",                    # optional, but nice
        }

    def _build_payload(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        model = kwargs.get("model", self.DEFAULT_MODEL)
        system_prompt = kwargs.get("system", "You are CortyxTower, an AI orchestrator assistant.")
        messages: List[Dict[str, str]] = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ]
        return {
            "model": model,
            "messages": messages,
        }

    def generate(self, prompt: str, **kwargs):
        """
        Generate text using OpenRouter with automatic fallback.
        """
        free_models = self.registry.list_free_models()
        model_ids = [m["id"] for m in free_models]

        if not model_ids:
            return "[OpenRouter] No free models available."

        errors = []

        for model in model_ids:
            try:
                payload = {
                    "model": model,
                    "messages": [{"role": "user", "content": prompt}]
                }

                headers = {
                    "Authorization": f"Bearer {self.api_key}",
                    "HTTP-Referer": "https://cortyxtower.local",
                    "X-Title": "CortyxTower"
                }

                resp = requests.post(
                    self.API_URL,
                    json=payload,
                    headers=headers,
                    timeout=20
                )
                resp.raise_for_status()

                data = resp.json()
                return data["choices"][0]["message"]["content"]

            except Exception as e:
                errors.append(f"{model}: {str(e)}")
                continue

        return f"[OpenRouter fallback failed]\n" + "\n".join(errors)
