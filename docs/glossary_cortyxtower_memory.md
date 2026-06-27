# Glossary – CortyxTower

This glossary defines all core terms used in the CortyxTower ecosystem.  
It ensures consistent understanding for humans, AI agents, and automated tools working across the project.

---

## Agent
A modular, autonomous component that performs a specific task or role.  
Agents can analyze, refactor, test, summarize, or orchestrate workflows.  
Examples: AnalystAgent, RefactorAgent, TestAgent.

---

## Agent Graph
A directed graph describing how agents interact, depend on each other, or pass results between nodes.  
Used for multi‑agent orchestration and workflow planning.

---

## Backend
A model provider or inference engine used to generate responses.  
Examples: Ollama, LM Studio, cloud providers.  
Backends are pluggable and selected by the routing engine.

---

## Backend Manager
The subsystem responsible for registering, selecting, and orchestrating backends.  
Implements fallback logic, priority rules, and health checks.

---

## Cluster
A group of CortyxTower nodes working together.  
Used for scaling, load balancing, and distributed inference.

---

## Cluster Node
A single execution unit inside a cluster.  
Nodes may run different backends or handle different workloads.

---

## Context
Ephemeral, task‑specific information provided to the LLM.  
Includes files, summaries, roadmap sections, and retrieved memory.  
Context is rebuilt per request and never stored long‑term.

---

## Context Loader
The component responsible for assembling context from project files, memory, and retrievers.  
Implements prioritization, filtering, and chunking.

---

## Context Graph
A structural representation of the project:  
files → modules → classes → functions → relationships.  
Used to generate high‑quality context for agents.

---

## DEMUX
A multi‑output orchestration pattern where one request fans out to multiple backends or agents.  
Results are merged or compared afterward.

---

## Embeddings
Vector representations of text used for semantic search and retrieval.  
Stored in `.cortyxtower/embeddings/`.

---

## Engine
A subsystem responsible for a core process (routing, workflows, etc.).  
Engines follow the naming pattern: `engine_<thing>.py`.

---

## Fallback Cascade
A routing strategy where CortyxTower tries multiple backends in order of priority until one succeeds.

---

## Graph Memory
A persistent knowledge graph stored in `.cortyxtower/graph/`.  
Nodes represent entities; edges represent relationships.  
Used for long‑term reasoning and retrieval.

---

## Human Memory
Human‑readable project knowledge stored in `docs/` as Markdown files.  
Examples: naming conventions, architecture rules, roadmap, decisions.

---

## Loader
A component that loads or prepares data for a subsystem.  
Naming pattern: `loader_<thing>.py`.

---

## Manager
A component responsible for registering, coordinating, or orchestrating a group of related modules.  
Naming pattern: `manager_<plural>.py`.

---

## Memory
Persistent, long‑term project knowledge.  
Includes human memory (docs) and machine memory (`.cortyxtower/`).  
Memory survives across sessions and is used to enrich context.

---

## Memory Graph
A structured representation of long‑term knowledge.  
Used for advanced retrieval, reasoning, and agent planning.

---

## Multi‑Backend Routing
The ability to choose between multiple inference engines based on task, cost, speed, or context.

---

## Multi‑Output
A mode where multiple models or agents produce results in parallel.  
Used for comparison, merging, or ensemble reasoning.

---

## Node
A single unit in a cluster or graph.  
In clusters: execution node.  
In graphs: entity node.

---

## Orchestrator
The high‑level system that coordinates agents, workflows, backends, and memory.  
CortyxTower is an orchestrator.

---

## Pipeline
A sequence of steps executed to process a request.  
Example: context → routing → backend → agents → workflows → output.

---

## Retriever
A component that fetches relevant information for context.  
Types: filesystem, embeddings, roadmap, graph.

---

## Routing
The decision‑making subsystem that selects backends, agents, and workflows.  
Implemented in `engine_routing.py`.

---

## Sandbox
A safe, isolated execution environment for running code, tests, or scripts.  
Used by agents to validate or execute generated code.

---

## Slot
A reserved output channel for multi‑output agents.  
Example: “analysis slot”, “refactor slot”, “test slot”.

---

## Subsystem
A self‑contained part of CortyxTower with a clear responsibility.  
Examples: backends, routing, memory, context, agents, workflows.

---

## Tool
An external capability that agents can call (e.g., read_file, write_file, run_script).  
Tools extend the system beyond pure LLM inference.

---

## Tool Registry
The component that registers and manages tools.  
Ensures safe execution and permission control.

---

## Workflow
A sequence of steps executed by agents or tools.  
Example: Analyze → Refactor → Test → Summarize.

---

## Workflow Engine
The subsystem that executes workflows, handles retries, and manages step transitions.

---

## Worker Pool
A group of worker processes or nodes used for parallel execution in cluster mode.

---

## Summary

This glossary defines the core vocabulary of CortyxTower:  
context, memory, agents, backends, clusters, workflows, tools, routing, graphs, and more.  
It ensures consistent understanding across the entire system and all contributors.
