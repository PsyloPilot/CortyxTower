from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, Dict, Any

# Import your real core modules (even if empty for now)
from cortyxtower.core.routingengine import Router
from cortyxtower.core.context import ContextLoader
from cortyxtower.core.memory import MemoryManager
from cortyxtower.core.agents import Agent
from cortyxtower.core.tools import ToolRegistry
from cortyxtower.core.graph import Graph
from cortyxtower.core.clusters import ClusterManager

# ---------------------------------------------------------
# FastAPI App
# ---------------------------------------------------------
app = FastAPI(
    title="CortyxTower API",
    version="0.1.0"
)

# ---------------------------------------------------------
# Instantiate Core Components
# ---------------------------------------------------------
router = Router()
context = ContextLoader()
memory = MemoryManager()
agent = Agent()
tools = ToolRegistry()
graph = Graph()
cluster = ClusterManager()

# ---------------------------------------------------------
# Request Models
# ---------------------------------------------------------
class AskRequest(BaseModel):
    prompt: str
    context: Optional[str] = None
    backend: Optional[str] = None

class WorkflowRequest(BaseModel):
    workflow: str
    params: Dict[str, Any]

class MemoryNodeRequest(BaseModel):
    id: str
    data: Dict[str, Any]

class ContextAddRequest(BaseModel):
    path: str

class BackendSelectRequest(BaseModel):
    backend: str

# ---------------------------------------------------------
# ASK
# ---------------------------------------------------------
@app.post("/api/v1/ask")
async def ask(req: AskRequest):
    return router.route_prompt(
        prompt=req.prompt,
        context=req.context,
        backend=req.backend
    )

# ---------------------------------------------------------
# WORKFLOW
# ---------------------------------------------------------
@app.post("/api/v1/workflow/run")
async def run_workflow(req: WorkflowRequest):
    return agent.run_workflow(req.workflow, req.params)

# ---------------------------------------------------------
# MEMORY
# ---------------------------------------------------------
@app.get("/api/v1/memory/node/{node_id}")
async def memory_get(node_id: str):
    return memory.get_node(node_id)

@app.post("/api/v1/memory/node")
async def memory_add(req: MemoryNodeRequest):
    return memory.add_node(req.id, req.data)

@app.delete("/api/v1/memory/node/{node_id}")
async def memory_delete(node_id: str):
    return memory.delete_node(node_id)

@app.get("/api/v1/memory/search")
async def memory_search(query: str):
    return memory.search(query)

# ---------------------------------------------------------
# BACKENDS
# ---------------------------------------------------------
@app.get("/api/v1/backend/list")
async def backend_list():
    return router.list_backends()

@app.post("/api/v1/backend/select")
async def backend_select(req: BackendSelectRequest):
    return router.select_backend(req.backend)

@app.get("/api/v1/backend/info/{backend}")
async def backend_info(backend: str):
    return router.backend_info(backend)

# ---------------------------------------------------------
# CONTEXT
# ---------------------------------------------------------
@app.get("/api/v1/context")
async def context_show():
    return context.show()

@app.post("/api/v1/context/add")
async def context_add(req: ContextAddRequest):
    return context.add(req.path)

@app.post("/api/v1/context/clear")
async def context_clear():
    return context.clear()

# ---------------------------------------------------------
# SYSTEM
# ---------------------------------------------------------
@app.get("/api/v1/system/status")
async def system_status():
    return {"status": "ok", "uptime": 0}

@app.post("/api/v1/system/restart")
async def system_restart():
    return {"status": "restarting"}

@app.get("/api/v1/system/version")
async def system_version():
    return {"version": "0.1.0"}
