Architecture Rules Guide
This document defines the architectural principles and structural rules for Python projects following this standard.
It ensures clarity, modularity, long‑term maintainability, and AI‑friendly design across all components.

1. Core Architectural Philosophy
Architecture must be modular, predictable, and explicit.

Each subsystem has a clear responsibility.

No hidden magic, no implicit behavior.

Prefer composition over inheritance.

Prefer small, focused modules over large, monolithic ones.

Architecture must be friendly to both humans and automated agents.

2. Layered Project Structure
A project should follow a clean, layered structure:

project/
api/
core/
memory/
routing/
tools/
agents/
models/
config/
utils/
docs/

Layer Rules
api/  
Contains HTTP or CLI interfaces. No business logic.

core/  
Contains the main logic of the system.
All subsystems live here (backends, clusters, workflows, etc.).

memory/  
Handles persistent knowledge, databases, graphs, and embeddings.

routing/  
Handles decision‑making, backend selection, and orchestration.

tools/  
Contains tool integrations and external capabilities.

agents/  
Contains autonomous or semi‑autonomous components.

models/  
Contains data models, schemas, and validation logic.

config/  
Contains configuration files, environment logic, and settings.

utils/  
Contains small helper functions.
Must not become a dumping ground.

docs/  
Contains human‑readable documentation and memory files.

3. Subsystem Rules
Backends
Each backend lives in its own file: backend_<variant>.py

A manager handles registration and selection.

A base class defines the interface.

Clusters
Folder name: clusters/

Nodes represent execution units.

Manager handles discovery and orchestration.

Routing
Engine lives in engine_routing.py

Must be deterministic and explicit.

No hidden heuristics.

Agents
Agents are modular, pluggable components.

Each agent lives in agent_<name>.py

Manager handles registration and execution.

Workflows
Folder name: workflows/

Engine lives in engine_workflows.py

Workflows must be declarative and predictable.

Tools
Tools extend system capabilities.

Each tool lives in tool_<name>.py

Manager handles registration and invocation.

Context
Loader lives in loader_context.py

Context is ephemeral and task‑specific.

Must not store long‑term knowledge.

Memory
Memory is persistent and long‑term.

Graph and embeddings live in a hidden folder (e.g., .cortyxtower/).

Human‑readable memory lives in docs/.

4. File Naming Architecture
To avoid collisions and improve discoverability:

Base classes: base_<thing>.py

Managers: manager_<plural>.py

Engines: engine_<thing>.py

Loaders: loader_<thing>.py

Implementations: <thing>_<variant>.py

This ensures:

zero filename collisions

predictable imports

easy auto‑discovery

AI‑friendly structure

5. Import & Dependency Architecture
No circular imports.

Subsystems must not depend on each other in a tangled way.

Use dependency injection where appropriate.

Keep external dependencies minimal.

Avoid heavy frameworks unless absolutely necessary.

6. Data Flow Rules
Data must flow top‑down, not sideways.

API → Routing → Core → Tools/Backends → Memory

No subsystem should reach “up” into API or UI layers.

No cross‑talk between unrelated subsystems.

7. Error Handling Architecture
Subsystems must raise clear, typed exceptions.

No silent failures.

Errors must be logged with context.

API layer converts exceptions into structured responses.

8. Configuration Architecture
All configuration lives in config/.

No hard‑coded paths or secrets.

Use environment variables or config files.

Subsystems must not read environment variables directly.

9. AI‑Friendly Architecture
To support automated agents:

Keep modules small and focused.

Use predictable naming.

Avoid dynamic imports unless necessary.

Keep responsibilities explicit.

Avoid clever abstractions that hide behavior.

Prefer declarative patterns where possible.

10. Documentation Architecture
Human‑readable memory files use a suffix:

<topic>_cortyxtower_memory.md

Examples:

naming_conventions_cortyxtower_memory.md

code_style_cortyxtower_memory.md

architecture_rules_cortyxtower_memory.md

Documentation must:

be clear and concise

avoid duplication

reflect the actual architecture

be updated when structure changes

11. Summary
This architecture ensures:

modularity

clarity

long‑term maintainability

AI‑friendliness

predictable structure

zero ambiguity

It is suitable for any modern Python project that values structure, readability, and extensibility.