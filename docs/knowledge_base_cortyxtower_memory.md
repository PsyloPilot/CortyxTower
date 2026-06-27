# Knowledge Base – CortyxTower

This document serves as the central index for all human‑readable memory files used by CortyxTower.  
It provides a structured overview of the project’s conventions, architecture, decisions, and long‑term knowledge.  
Every file listed here is part of the persistent project memory and should be kept up to date as the project evolves.

---

## 1. Purpose of This Knowledge Base

The knowledge base exists to:

- give humans and AI agents a single entry point into all project knowledge  
- ensure consistent understanding across the entire system  
- prevent duplicated or conflicting information  
- provide a stable reference for architecture, naming, workflows, and decisions  
- document the “why” behind the project’s structure  

This file should always be the first place to look when onboarding a new contributor or AI agent.

---

## 2. Memory Files Overview

Below is the complete list of human‑readable memory files maintained by CortyxTower.  
Each file has a clear purpose and should be updated when relevant changes occur.

### Naming Conventions  
**File:** naming_conventions_cortyxtower_memory.md  
Defines all naming rules for files, folders, classes, functions, variables, constants, and documentation.  
Ensures clarity, predictability, and zero collisions across the project.

### Code Style  
**File:** code_style_cortyxtower_memory.md  
Defines the coding standards for Python projects using this architecture.  
Includes formatting, imports, type hints, comments, error handling, logging, and AI‑friendly conventions.

### Architecture Rules  
**File:** architecture_rules_cortyxtower_memory.md  
Describes the architectural principles, subsystem responsibilities, folder semantics, and design philosophy.  
Explains why the project is structured the way it is.

### File Structure  
**File:** file_structure_cortyxtower_memory.md  
Defines the recommended folder layout for projects using CortyxTower.  
Explains the purpose of each folder and the naming patterns for files.

### Roadmap  
**File:** roadmap_cortyxtower_memory.md  
Outlines the long‑term development plan for CortyxTower.  
Includes phases from v0.1 to v1.0 and beyond, covering context, memory, agents, workflows, clusters, and integrations.

### Decisions  
**File:** decisions_cortyxtower_memory.md  
Records all major architectural and design decisions.  
Explains the reasoning behind each choice and its implications.

### Glossary  
**File:** glossary_cortyxtower_memory.md  
Defines all core terms used in the CortyxTower ecosystem.  
Ensures consistent vocabulary for humans and AI agents.

---

## 3. How These Files Work Together

The memory files form a layered knowledge system:

- **Naming conventions** define how things are called.  
- **Code style** defines how things are written.  
- **Architecture rules** define how things are structured.  
- **File structure** defines where things live.  
- **Roadmap** defines where the project is going.  
- **Decisions** define why things are the way they are.  
- **Glossary** defines what things mean.

Together, they form the **human‑readable memory** of the project.

---

## 4. Relationship to Machine Memory

Human memory lives in `docs/`.  
Machine memory lives in `.cortyxtower/`.

Machine memory includes:

- embeddings  
- graph data  
- caches  
- logs  

Human memory includes:

- architecture  
- naming  
- decisions  
- roadmap  
- structure  
- glossary  

This separation ensures clarity, safety, and maintainability.

---

## 5. Updating the Knowledge Base

Whenever a new memory file is added, or an existing one is renamed or removed:

1. Update this index.  
2. Add a short description of the file.  
3. Ensure the file follows the `<topic>_cortyxtower_memory.md` naming pattern.  
4. Ensure the file is placed in `docs/`.  
5. Ensure machine memory remains in `.cortyxtower/`.

This keeps the knowledge base consistent and discoverable.

---

## 6. Summary

This knowledge base is the central hub for all CortyxTower project knowledge.  
It links together the naming conventions, code style, architecture rules, file structure, roadmap, decisions, and glossary.  
It ensures that both humans and AI agents operate with the same understanding of the project’s structure, goals, and principles.

Keeping this file up to date is essential for the long‑term health of the project.
