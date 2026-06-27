from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Load environment variables from .env (if present)
from dotenv import load_dotenv
from pathlib import Path
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)


# Backend Manager
from core.backends.manager_backends import BackendManager

# Initialize backend manager once at startup
backend_manager = BackendManager()

# ---------------------------------------------------------
# FastAPI App
# ---------------------------------------------------------
app = FastAPI(
    title="CortyxTower API",
    version="0.1.0",
    description="Hybrid AI Orchestrator – Context, Memory, Routing, Agents, Workflows"
)

# ---------------------------------------------------------
# Request Models
# ---------------------------------------------------------
class AskRequest(BaseModel):
    prompt: str
    backend: str = "auto"
    mode: str = "chat"
    context: str | None = None

class WorkflowRequest(BaseModel):
    workflow: str
    params: dict = {}

class MemoryNode(BaseModel):
    id: str
    data: dict

# ---------------------------------------------------------
# ASK Endpoint (now wired to backend manager)
# ---------------------------------------------------------
@app.post("/api/v1/ask")
def ask(req: AskRequest):
    text = backend_manager.generate(req.prompt, backend_name=req.backend)
    return {"response": text}

# ---------------------------------------------------------
# WORKFLOW Endpoint (placeholder)
# ---------------------------------------------------------
@app.post("/api/v1/workflow/run")
def run_workflow(req: WorkflowRequest):
    return {
        "summary": f"Workflow '{req.workflow}' executed.",
        "patch": {}
    }

# ---------------------------------------------------------
# MEMORY Endpoints (placeholder)
# ---------------------------------------------------------
@app.get("/api/v1/memory/node/{node_id}")
def memory_get(node_id: str):
    return {"id": node_id, "data": {}}

@app.post("/api/v1/memory/node")
def memory_add(node: MemoryNode):
    return {"status": "ok", "node": node.id}

@app.delete("/api/v1/memory/node/{node_id}")
def memory_delete(node_id: str):
    return {"status": "deleted", "node": node_id}

# ---------------------------------------------------------
# BACKEND Endpoints (now real)
# ---------------------------------------------------------
@app.get("/api/v1/backend/list")
def backend_list():
    return {
        "available": backend_manager.list_available(),
        "unavailable": backend_manager.list_unavailable(),
    }

@app.get("/api/v1/backend/info/{backend}")
def backend_info(backend: str):
    b = backend_manager.get_backend(backend)
    if not b:
        return {"error": f"Backend '{backend}' not found"}
    return b.health()

@app.post("/api/v1/backend/select")
def backend_select(payload: dict):
    backend = payload.get("backend")
    b = backend_manager.get_backend(backend)
    if not b:
        return {"error": f"Backend '{backend}' not found"}
    if not b.available:
        return {"error": f"Backend '{backend}' is unavailable"}
    return {"selected": backend}

# ---------------------------------------------------------
# BACKEND MODEL Endpoints (free models)
# ---------------------------------------------------------

@app.get("/api/v1/backend/models/browser")
def backend_models_browser():
    backend = backend_manager.get_backend("openrouter")
    if not backend:
        return {"error": "OpenRouter backend not found"}

    registry = backend.registry

    # all models
    all_models = registry._fetch_models()

    # free models (using improved filter)
    free_models = registry._filter_free(all_models)

    # simple “cheap” heuristic: lowest prompt price
    def price_or_inf(m):
        pricing = m.get("pricing") or {}
        p = pricing.get("prompt")
        return p if isinstance(p, (int, float)) else float("inf")

    sorted_by_price = sorted(all_models, key=price_or_inf)

    # UI-friendly projection
    def project(m):
        return {
            "id": m.get("id"),
            "name": m.get("name"),
            "context_length": m.get("context_length"),
            "pricing": m.get("pricing"),
            "billing": m.get("billing"),
            "tokens_per_dollar": m.get("tokens_per_dollar"),
        }

    return {
        "total": len(all_models),
        "free_count": len(free_models),
        "free": [project(m) for m in free_models],
        "cheapest_top_20": [project(m) for m in sorted_by_price[:20]],
    }

@app.get("/api/v1/backend/models/free")
def backend_models_free():
    backend = backend_manager.get_backend("openrouter")
    if not backend:
        return {"count": 0, "models": []}

    free = backend.registry.list_free_models()
    return {
        "count": len(free),
        "models": [
            {
                "id": m.get("id"),
                "name": m.get("name"),
                "context_length": m.get("context_length"),
                "pricing": m.get("pricing")
            }
            for m in free
        ]
    }




# ---------------------------------------------------------
# CONTEXT Endpoints (placeholder)
# ---------------------------------------------------------
@app.get("/api/v1/context")
def context_show():
    return {"context": []}

@app.post("/api/v1/context/add")
def context_add(payload: dict):
    return {"added": payload.get("path")}

@app.post("/api/v1/context/clear")
def context_clear():
    return {"status": "cleared"}

# ---------------------------------------------------------
# SYSTEM Endpoints
# ---------------------------------------------------------
@app.get("/api/v1/system/status")
def system_status():
    return {"status": "running"}

@app.post("/api/v1/system/restart")
def system_restart():
    return {"status": "restarting"}

@app.get("/api/v1/system/version")
def system_version():
    return {"version": "0.1.0"}

# ---------------------------------------------------------
# PyCharm-Friendly Entrypoint
# ---------------------------------------------------------
if __name__ == "__main__":
    uvicorn.run(
        "cortyxtower.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
