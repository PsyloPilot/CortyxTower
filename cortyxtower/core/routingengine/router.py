# cortyxtower/core/routingengine.py

from cortyxtower.core.backends.backend_ollama import call_ollama
from cortyxtower.core.backends import call_lmstudio
from cortyxtower.core.backends import call_cloud


def route_request(prompt: str,
                  mode: str,
                  backend: str,
                  context: dict,
                  memory: dict):
    """
    Entscheidet, welches Backend genutzt wird.
    Später: Prioritäten, Kosten, DEMUX, Multi-Agent.
    """

    # 1) Kontext + Memory in Prompt einbetten
    full_prompt = build_full_prompt(prompt, context, memory)

    # 2) Backend-Auswahl
    if backend == "ollama":
        return call_ollama(full_prompt, mode), "ollama"

    if backend == "lmstudio":
        return call_lmstudio(full_prompt, mode), "lmstudio"

    if backend == "cloud":
        return call_cloud(full_prompt, mode), "cloud"

    # 3) AUTO-Modus (lokal bevorzugt)
    try:
        return call_ollama(full_prompt, mode), "ollama"
    except Exception:
        pass

    try:
        return call_lmstudio(full_prompt, mode), "lmstudio"
    except Exception:
        pass

    # 4) Fallback Cloud
    return call_cloud(full_prompt, mode), "cloud"


def build_full_prompt(prompt: str, context: dict, memory: dict) -> str:
    """
    Baut den finalen Prompt zusammen.
    Später: Prompt-Templates, System-Prompts, Rollen, Agenten.
    """
    ctx = context.get("text", "")
    mem = memory.get("notes", "")

    return f"""
# CONTEXT
{ctx}

# MEMORY
{mem}

# USER REQUEST
{prompt}
"""
