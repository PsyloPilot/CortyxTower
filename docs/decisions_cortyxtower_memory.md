# Architecture & Design Decisions – CortyxTower

This document records the key architectural and design decisions for CortyxTower.  
It serves as a long‑term memory of *why* things are the way they are, so humans and AI agents can reason about the system consistently.

---

## 1. Project Role of CortyxTower

**Decision:**  
CortyxTower is an engine, not the project itself.

**Details:**
- CortyxTower is a generic AI orchestrator.
- It operates *on* other projects, not inside them.
- Project‑specific knowledge (roadmaps, structure, conventions) lives in the target project’s repository, not in the CortyxTower repo.

**Implication:**
- CortyxTower must treat each project as an external “world”.
- Memory, context, and configuration are project‑scoped, not global.

---

## 2. Separation of Human Memory vs Machine Memory

**Decision:**  
Human‑readable memory and machine‑generated memory are strictly separated.

**Details:**
- Human memory lives in `docs/` as Markdown files.
- Machine memory lives in a hidden folder: `.cortyxtower/`.
- No binary or semi‑binary data is stored in `docs/`.

**Implication:**
- Humans know where to look for knowledge.
- AI tools know where to read/write internal data.
- Git diffs stay clean and readable.

---

## 3. Naming Pattern for Human Memory Files

**Decision:**  
Human memory files use a CortyxTower‑specific suffix.

**Pattern:**
- `<topic>_cortyxtower_memory.md`

**Examples:**
- `naming_conventions_cortyxtower_memory.md`
- `code_style_cortyxtower_memory.md`
- `architecture_rules_cortyxtower_memory.md`
- `file_structure_cortyxtower_memory.md`
- `roadmap_cortyxtower_memory.md`
- `decisions_cortyxtower_memory.md`

**Reasoning:**
- Suffix keeps filenames readable for humans.
- CortyxTower is clearly identified as the source/consumer.
- Zero collisions with existing project docs (e.g., `roadmap.md`).

---

## 4. Hidden Machine Folder: `.cortyxtower/`

**Decision:**  
All machine‑generated data is stored in a hidden folder at project root.

**Structure:**
- `.cortyxtower/graph/` → nodes.json, edges.json
- `.cortyxtower/embeddings/` → index.json, vectors.bin
- `.cortyxtower/logs/` → memory_events.txt
- `.cortyxtower/cache/` → retrieval_cache.json

**Reasoning:**
- Follows established conventions (`.git/`, `.vscode/`, `.idea/`, `.cursor/`, `.continue/`).
- Keeps internal data out of the way of humans.
- Allows optional `.gitignore` for heavy or volatile data.

---

## 5. Prefix vs Suffix Strategy

**Decision:**  
- **Code** uses **prefixes** for roles.  
- **Docs** use **suffixes** for roles.

**Code Examples:**
- `base_backend.py`
- `manager_backends.py`
- `engine_routing.py`
- `loader_context.py`
- `agent_code.py`
- `tool_git.py`

**Docs Examples:**
- `naming_conventions_cortyxtower_memory.md`
- `file_structure_cortyxtower_memory.md`

**Reasoning:**
- Prefixes are ideal for auto‑discovery and imports.
- Suffixes are ideal for human readability and searchability in docs.

---

## 6. Plural vs Singular Folder Names

**Decision:**
- Collections use plural folder names.
- Conceptual subsystems use singular folder names.

**Plural (collections):**
- `backends/`
- `agents/`
- `tools/`
- `clusters/`
- `workflows/`

**Singular (concepts):**
- `context/`
- `memory/`
- `routing/`

**Reasoning:**
- Plural indicates “many of a kind”.
- Singular indicates “one conceptual subsystem”.
- Improves mental model and discoverability.

---

## 7. Context vs Memory Separation

**Decision:**  
Context and memory are separate subsystems with different lifecycles.

**Context:**
- Ephemeral, task‑specific.
- Rebuilt per request.
- Limited by LLM context window.
- Lives in the *pipeline*, not on disk (except for source files).

**Memory:**
- Persistent, long‑term.
- Survives across sessions.
- Stored in `.cortyxtower/` and `docs/`.
- Represents project knowledge, decisions, and structure.

**Reasoning:**
- Context = what the LLM sees *now*.
- Memory = what the system remembers *over time*.
- Mixing them would break both clarity and behavior.

---

## 8. Git Integration for Memory

**Decision:**  
Human‑readable memory is versioned with the project; machine memory is optional.

**Details:**
- `docs/*_cortyxtower_memory.md` is always committed.
- `.cortyxtower/` may be:
  - fully ignored,
  - partially committed,
  - or selectively tracked (e.g., graph only).

**Reasoning:**
- Human knowledge is part of the project’s long‑term history.
- Machine data can be large, volatile, or environment‑specific.
- Teams can choose their own Git strategy for `.cortyxtower/`.

---

## 9. Role of CortyxTower in Project Structure

**Decision:**  
CortyxTower does not enforce a single project layout, but recommends one.

**Recommended Layout:**
- `api/` – external interfaces
- `core/` – main logic and subsystems
- `memory/` – project‑specific persistence layer
- `routing/` – decision and orchestration logic
- `tools/` – external capabilities
- `agents/` – autonomous components
- `models/` – data models and schemas
- `config/` – configuration and environment
- `utils/` – small helpers
- `docs/` – documentation and human memory
- `.cortyxtower/` – machine memory

**Reasoning:**
- Provides a strong default without being rigid.
- Works well with AI agents and human developers.
- Scales from small to large projects.

---

## 10. AI‑Friendly Design as a First‑Class Goal

**Decision:**  
CortyxTower is designed from the start to be AI‑friendly.

**Details:**
- Clear, predictable naming.
- Small, focused modules.
- No hidden side effects.
- Explicit responsibilities.
- Documentation aligned with structure.
- Memory and context explicitly modeled.

**Reasoning:**
- AI agents are first‑class collaborators.
- The system must be easy to navigate and reason about for both humans and LLMs.

---

## 11. Change Management for Decisions

**Decision:**  
This file is the canonical place for high‑level architectural decisions.

**Rules:**
- Any major structural or architectural change must be reflected here.
- Each new decision should be added with:
  - a short title,
  - the decision,
  - the reasoning,
  - and implications if relevant.
- Old decisions are not deleted; they are updated or marked as superseded.

**Reasoning:**
- Prevents “why did we do this?” confusion.
- Helps onboard new contributors (human or AI).
- Keeps architecture intentional, not accidental.

---

## 12. Summary

This document captures the core decisions that define how CortyxTower is structured and how it interacts with projects:

- Engine vs project separation  
- Human vs machine memory separation  
- Suffix‑based naming for memory docs  
- Hidden `.cortyxtower/` for internal data  
- Prefix vs suffix strategy (code vs docs)  
- Plural vs singular folder semantics  
- Context vs memory lifecycle separation  
- Git strategy for memory  
- Recommended project layout  
- AI‑friendly design as a core principle  

These decisions are the backbone of CortyxTower’s architecture and should only be changed deliberately, never accidentally.
