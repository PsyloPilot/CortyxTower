# Naming Conventions Guide

This document defines the mandatory naming conventions for Python projects following this standard.  
The goal is to ensure clarity, consistency, predictability, and long‑term maintainability across codebases, tools, and automated agents.

---

## 1. General Principles

- Names must be descriptive, predictable, and consistent.
- Avoid abbreviations unless they are universally understood.
- Prefer clarity over cleverness.
- Names should reflect responsibility, not implementation details.

---

## 2. Python Naming Rules

### Modules & Files
- Use snake_case.
- File names must be unique across the project.
- Avoid generic names like utils.py, helpers.py, manager.py, base.py.

### Classes
- Use PascalCase.
- Class names must reflect their role (e.g., BackendManager, ClusterNode).

### Functions & Methods
- Use snake_case.
- Function names must describe the action or behavior.

### Variables
- Use snake_case.
- Keep names short but meaningful.

### Constants
- Use UPPER_SNAKE_CASE.

### Private Members
- Prefix with a single leading underscore.

---

## 3. File Naming Patterns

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

Examples:
- backend_ollama.py
- cluster_node.py
- engine_routing.py
- loader_context.py
- agent_code.py

---

## 4. Folder Naming Rules

Folders representing collections must be plural:
- backends/
- agents/
- tools/
- clusters/
- workflows/

Conceptual subsystems remain singular:
- context/
- memory/
- routing/

---

## 5. Documentation Naming Rules

Human‑readable memory files use a suffix:

<topic>_cortyxtower_memory.md

Examples:
- naming_conventions_cortyxtower_memory.md
- architecture_rules_cortyxtower_memory.md
- roadmap_cortyxtower_memory.md

This ensures:
- zero collisions
- perfect readability
- clear purpose
- consistent structure

---

## 6. AI‑Friendly Naming

To support automated tools and LLMs:

- Keep names explicit and predictable.
- Avoid ambiguous terms.
- Prefer backend_manager.py over manager.py.
- Prefer cluster_node.py over node.py.
- Prefer engine_routing.py over routing.py.

---

## 7. Summary

This naming system ensures:

- clarity
- consistency
- searchability
- plugin‑friendliness
- zero filename collisions
- long‑term maintainability

It is suitable for any Python project that values structure and predictability.
