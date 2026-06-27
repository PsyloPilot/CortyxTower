# cortyxtower/core/memory.py

import json
from pathlib import Path


def load_memory(project_path: str = None, keys: list[str] = None) -> dict:
    """
    Lädt das Memory für ein Projekt.
    Später: Memory-Graph, Embeddings, Priorisierung.
    """

    if not project_path:
        return {}

    mem_file = Path(project_path) / ".cortyxtower_memory.json"

    if not mem_file.exists():
        return {}

    try:
        data = json.loads(mem_file.read_text(encoding="utf-8"))
    except Exception:
        return {}

    if keys:
        return {k: data.get(k, "") for k in keys}

    return data


def update_memory(project_path: str,
                  memory: dict,
                  last_prompt: str,
                  last_response: str):
    """
    Speichert neue Erkenntnisse.
    Später: Memory-Policies, Summaries, Episoden.
    """

    if not project_path:
        return

    mem_file = Path(project_path) / ".cortyxtower_memory.json"

    # Minimal: letzte Interaktion speichern
    memory["last_prompt"] = last_prompt
    memory["last_response"] = last_response

    try:
        mem_file.write_text(
            json.dumps(memory, indent=2, ensure_ascii=False),
            encoding="utf-8"
        )
    except Exception:
        pass
