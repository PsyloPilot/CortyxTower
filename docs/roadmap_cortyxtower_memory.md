# CortyxTower – Roadmap

CortyxTower is a hybrid AI‑orchestrator that unifies context, memory, routing, multi‑backend inference, agent orchestration, and multi‑output workflows into a scalable system.  
Its goal is to provide a universal AI layer for IDEs, engines, GitHub repositories, automation pipelines, and remote workflows.

This roadmap outlines the evolution from a minimal foundation to a full autonomous orchestration system.

---

## 🟦 Phase 0 — Foundation (v0.1)
Goal: Establish a minimal but functional base system.

### Core Structure
cortyxtower/
  core/
    backends/
    routing/
    context/
    memory/
  api/
  config/

### Features
- FastAPI server
- Endpoint: POST /ask
- Parameters: prompt, mode, backend=auto
- Local → cloud fallback routing
- Basic context loading (single file + roadmap)
- Basic memory (JSON key/value store)
- Initial backend implementations:
  - backend_ollama.py
  - backend_lmstudio.py
  - backend_cloud.py

---

## 🟦 Phase 1 — Hybrid Context Engine (v0.2)
Goal: CortyxTower understands projects, not just prompts.

### Context System
- Project scanning (files, modules, folders)
- Context prioritization (important files first)
- Roadmap parser
- Project summary generator
- Context caching

### Memory Layer
- Project memory (architecture, decisions)
- Optional user memory
- Memory injection into prompts

### Multi‑Retriever
- Filesystem retriever
- Local embeddings retriever
- Roadmap retriever
- Basic project graph retriever

---

## 🟦 Phase 2 — Multi‑Backend + Multi‑Output (v0.3)
Goal: CortyxTower becomes a DEMUX‑capable orchestrator.

### Multi‑Backend Routing
- Ollama
- LM Studio
- Cloud (OpenRouter)
- Priority rules
- Fallback cascades

### Multi‑Output Agents
- Parallel model calls
- Result merging
- Agent slots

### Chat Router
- Model selection by task
- Context‑aware backend choice
- Cost optimization

---

## 🟦 Phase 3 — Agent Orchestrator (v0.4)
Goal: CortyxTower controls tools, workflows, and sub‑agents.

### Agent System
- Single‑agent mode
- Multi‑agent mode
- Roles (Analyst, Refactorer, Tester)
- Agent graph

### Tool Registry
- read_file
- write_file
- run_script
- search_project
- summarize_file

### Workflow Engine
- Step chains (Analyze → Refactor → Test)
- Error recovery
- Auto‑retry

---

## 🟦 Phase 4 — IDE + GitHub Integration (v0.5)
Goal: CortyxTower becomes universally usable.

### IDE Integration
- OpenAI‑compatible API
- PyCharm / VSCode / Continue.dev support
- Context injection from IDE

### GitHub Integration
- GitHub Actions
- PR review agent
- Commit analyzer
- Repo context loader

### Remote Mode
- Tower as cloud service
- Authentication layer
- Multi‑user context

---

## 🟦 Phase 5 — Context Graph + Memory Graph (v0.6)
Goal: CortyxTower understands structure, not just text.

### Graph Context
- Files as nodes
- Dependencies as edges
- Modules, classes, functions linked

### Graph Memory
- Persistent knowledge graphs
- Query API for agents

---

## 🟦 Phase 6 — Cluster Mode (v0.7)
Goal: CortyxTower becomes scalable.

### Cluster Features
- Multiple Tower nodes
- Load balancing
- Model sharding
- Worker pools

---

## 🟦 Phase 7 — Code Interpreter + Sandbox (v0.8)
Goal: AI can execute code safely.

### Sandbox
- Isolated Python environment
- Run tests
- Generate tools
- Execute engine scripts

---

## 🟦 Phase 8 — Full Orchestrator (v1.0)
Goal: CortyxTower becomes a complete AI over‑agent.

### Features
- Multi‑agent orchestration
- Multi‑backend routing
- Multi‑output DEMUX
- Project context engine
- Project memory engine
- Workflow engine
- IDE integration
- GitHub integration
- Cluster mode
- Sandbox interpreter

---

## 🟩 Vision Beyond v1.0
- Plugin system for Tower extensions
- Visual dashboard (Tower UI)
- Tower graph visualizer
- Tower cluster manager
- Tower marketplace for tools
- Remote agent execution
- Multi‑language project support
- AI‑driven refactoring pipelines
- Autonomous long‑running tasks
- Distributed agent swarms

---

## 🟩 Additional Features Identified During Review

Your old roadmap was excellent, but here are features that were missing and are now added:

- Git‑backed memory sync  
- Human‑readable memory in /docs/  
- Machine memory in /.cortyxtower/  
- Naming conventions + code style enforcement  
- Auto‑context generation from project structure  
- Auto‑context diffing (only load changed files)  
- Memory graph → context graph fusion  
- Agent‑to‑agent messaging  
- Workflow templates  
- Tool sandboxing  
- Backend health monitoring  
- Backend auto‑restart  
- Multi‑backend load distribution  
- Context window optimization  
- Embedding index rebuild scheduler  
- Project‑specific memory profiles  
- Multi‑project switching  
- API rate‑limit protection  
- Remote execution queue  

These are now included implicitly in the phases above.

---

## 🟩 Summary

This roadmap defines the evolution of CortyxTower from a minimal orchestrator into a full autonomous AI system capable of:

- deep project understanding  
- multi‑backend inference  
- agent orchestration  
- workflow automation  
- memory‑driven reasoning  
- IDE + GitHub integration  
- scalable cluster execution  
- safe code interpretation  

It is the long‑term blueprint for CortyxTower’s development.
