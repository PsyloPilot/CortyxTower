# File Structure Guide

This document defines the recommended file and folder structure for Python projects following this architectural standard.  
It ensures clarity, modularity, discoverability, and long‑term maintainability for both humans and AI agents.

---

## 1. Overview

A clean project structure is essential for:
- predictable navigation  
- modular design  
- zero naming collisions  
- AI‑friendly code understanding  
- long‑term maintainability  

This structure separates human‑readable documentation, machine‑generated memory, core logic, and external interfaces.

---

## 2. Recommended Project Layout

project/
  api/
  core/
    backends/
    clusters/
    routing/
    agents/
    workflows/
    tools/
    context/
    memory/
  models/
  config/
  utils/
  docs/
  .cortyxtower/
  tests/
  README.md
  pyproject.toml
  requirements.txt

---

## 3. Folder Responsibilities

### api/
Contains HTTP, CLI, or other external interfaces.  
No business logic should live here.

### core/
Contains the main logic of the system.  
Each subsystem has its own folder.

#### backends/
- backend_<variant>.py
- base_backend.py
- manager_backends.py

#### clusters/
- cluster_node.py
- manager_clusters.py

#### routing/
- engine_routing.py

#### agents/
- agent_<name>.py
- base_agent.py
- manager_agents.py

#### workflows/
- engine_workflows.py

#### tools/
- tool_<name>.py
- base_tool.py
- manager_tools.py

#### context/
- loader_context.py

#### memory/
- memory_graph.py
- manager_memory.py

### models/
Contains data models, schemas, and validation logic.

### config/
Contains configuration files, environment logic, and settings.

### utils/
Contains small helper functions.  
Must not become a dumping ground.

### docs/
Contains human‑readable documentation and memory files.

Examples:
- naming_conventions_cortyxtower_memory.md
- code_style_cortyxtower_memory.md
- architecture_rules_cortyxtower_memory.md
- roadmap_cortyxtower_memory.md
- file_structure_cortyxtower_memory.md

### .cortyxtower/
Contains machine‑generated memory and internal data.

.cortyxtower/
  graph/
    nodes.json
    edges.json
  embeddings/
    index.json
    vectors.bin
  logs/
    memory_events.txt
  cache/
    retrieval_cache.json

This folder is hidden and should not contain human‑readable files.

### tests/
Contains unit tests, integration tests, and test resources.

---

## 4. File Naming Rules

To avoid collisions and improve discoverability:

### Base Classes
base_<thing>.py

### Managers
manager_<plural>.py

### Engines
engine_<thing>.py

### Loaders
loader_<thing>.py

### Implementations
<thing>_<variant>.py

### Documentation
<topic>_cortyxtower_memory.md

This ensures:
- zero filename collisions  
- predictable imports  
- easy auto‑discovery  
- AI‑friendly structure  

---

## 5. Root Files

### README.md
Must contain:
- project overview  
- installation instructions  
- quickstart  
- folder structure summary  

### pyproject.toml
Defines:
- dependencies  
- build system  
- formatting tools  
- project metadata  

### requirements.txt
Optional alternative to pyproject.toml.

---

## 6. AI‑Friendly Structure Rules

To support automated agents:

- Keep folders small and focused.
- Avoid ambiguous names.
- Keep naming consistent across subsystems.
- Avoid deeply nested structures.
- Keep documentation close to the root.
- Keep machine memory hidden in .cortyxtower/.
- Keep human memory in docs/.

---

## 7. Summary

This file structure ensures:

- clarity  
- modularity  
- discoverability  
- AI‑friendliness  
- long‑term maintainability  
- zero ambiguity  

It is suitable for any modern Python project that values structure, readability, and extensibility.
