# cortyxtower/core/loader_context.py

import os
from pathlib import Path


def build_context(project_path: str = None,
                  files: list[str] = None,
                  mode: str = "code") -> dict:
    """
    Baut den Kontext für die Anfrage.
    Später: Embeddings, Graph, Priorisierung, Caching.
    """

    context_text = ""

    # 1) Explizite Dateien laden
    if files:
        for f in files:
            context_text += load_file_safe(f)

    # 2) Projektkontext laden
    if project_path:
        context_text += load_project_overview(project_path)

        if mode == "roadmap":
            context_text += load_roadmap(project_path)

    return {
        "text": context_text,
        "mode": mode,
        "project_path": project_path
    }


def load_file_safe(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f"\n# FILE: {path}\n{f.read()}\n"
    except Exception:
        return f"\n# FILE: {path} (unreadable)\n"


def load_project_overview(project_path: str) -> str:
    """
    Lädt README.md oder andere zentrale Dateien.
    Später: Projektgraph, Modul-Analyse.
    """
    readme = Path(project_path) / "README.md"
    if readme.exists():
        return load_file_safe(str(readme))
    return ""


def load_roadmap(project_path: str) -> str:
    """
    Lädt roadmap_cortyxtower_memory.md, falls vorhanden.
    """
    roadmap = Path(project_path) / "roadmap_cortyxtower_memory.md"
    if roadmap.exists():
        return load_file_safe(str(roadmap))
    return ""
