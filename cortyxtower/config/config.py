# cortyxtower/config/config.py

import yaml
from pathlib import Path


class TowerConfig:
    """
    Zentrale Konfiguration für CortyxTower.
    Lädt config.yaml und stellt sie als Python-Objekt bereit.

    Später:
    - Modell-Prioritäten
    - Backend-Policies
    - Kostenlimits
    - Agenten-Profile
    - Cluster-Konfiguration
    """

    def __init__(self, config_path: str | None = None):
        self.config_path = config_path or self._default_path()
        self.data = self._load()

    # ------------------------------------------------------------
    # Intern
    # ------------------------------------------------------------

    def _default_path(self) -> Path:
        root = Path(__file__).resolve().parents[2]
        return root / "config.yaml"

    def _load(self) -> dict:
        if not Path(self.config_path).exists():
            return self._default_config()

        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        except Exception:
            return self._default_config()

    # ------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------

    def get_backend_priority(self) -> list[str]:
        """
        Reihenfolge, in der Backends im AUTO-Modus probiert werden.
        """
        return self.data.get("backend_priority", ["ollama", "lmstudio", "cloud"])

    def get_model(self, backend: str) -> str:
        """
        Gibt das Standardmodell für ein Backend zurück.
        """
        models = self.data.get("models", {})
        return models.get(backend, "")

    def get_backend_url(self, backend: str) -> str:
        """
        Gibt die URL eines Backends zurück.
        """
        urls = self.data.get("backend_urls", {})
        return urls.get(backend, "")

    def get_agent_profiles(self) -> dict:
        """
        Später: Agenten-Konfigurationen (Analyst, Refactorer, Tester, Reviewer).
        """
        return self.data.get("agents", {})

    def get_memory_settings(self) -> dict:
        """
        Memory-Policies: Größe, Priorisierung, Episoden.
        """
        return self.data.get("memory", {})

    # ------------------------------------------------------------
    # Defaults
    # ------------------------------------------------------------

    def _default_config(self) -> dict:
        return {
            "backend_priority": ["ollama", "lmstudio", "cloud"],

            "backend_urls": {
                "ollama": "http://localhost:11434/api/generate",
                "lmstudio": "http://localhost:1234/v1/chat/completions",
                "cloud": "https://openrouter.ai/api/v1/chat/completions"
            },

            "models": {
                "ollama": "llama3.1:8b",
                "lmstudio": "lmstudio-community/llama-3.1-8b-instruct",
                "cloud": "anthropic/claude-3.5-sonnet"
            },

            "memory": {
                "max_entries": 50,
                "summary_threshold": 10
            },

            "agents": {
                "default": {
                    "temperature": 0.2,
                    "max_tokens": 4096
                }
            }
        }
