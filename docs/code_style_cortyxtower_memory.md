# Code Style Guide

This document defines the mandatory coding conventions for Python projects following this standard.  
It is designed for human developers, automated tools, and AI agents working together in a shared codebase.

---

## 1. Language & Documentation

- All code, comments, docstrings, and commit messages must be written in English.
- Optional localized documentation may be placed under docs/<lang>/.

---

## 2. Naming Conventions

Follow the rules defined in naming_conventions_cortyxtower_memory.md.

Key points:
- Modules: snake_case
- Files: snake_case.py
- Classes: PascalCase
- Functions: snake_case
- Variables: snake_case
- Constants: UPPER_SNAKE_CASE
- Private members: _leading_underscore

---

## 3. Project Structure

Projects should follow a clean, layered architecture:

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

Rules:
- No circular imports.
- Each module has a single responsibility.
- Avoid “god modules” that do too much.
- Keep files short and readable.

---

## 4. Imports & Dependencies

### Import Order
1. Standard library
2. Third‑party packages
3. Internal modules

### Dependency Rules
- Keep dependencies minimal.
- Prefer Python built‑ins.
- Avoid heavy frameworks unless necessary.

---

## 5. Type Hints

- Use full type hints everywhere.
- Use typing for generics.
- Use Pydantic for API models.
- Static checking with mypy is optional but recommended.

---

## 6. Docstrings & Comments

### Docstrings
- Use Google‑style or NumPy‑style docstrings.
- Every public function and class must have a docstring.

### Comments
- Explain why, not what.
- Keep comments short and meaningful.
- No non‑English comments in code.

---

## 7. Error Handling

- Fail loudly during development.
- Fail gracefully in production.
- Use custom exception classes.
- Never swallow exceptions silently.
- Always log errors with context.

---

## 8. Logging

- Use Python’s logging module.
- Do not use print() in production.
- Log levels: DEBUG, INFO, WARNING, ERROR, CRITICAL.
- Never log sensitive data.

---

## 9. API Design (FastAPI or similar)

- All endpoints under /api/v1/.
- Use Pydantic models for request/response.
- Keep endpoints thin; business logic lives in core/.
- Always return structured JSON.

---

## 10. Memory & Database Rules

### SQLite
- Use a single file (e.g., memory.db).
- Use migrations if schema grows.
- Keep tables normalized.
- Use foreign keys for edges.
- Prefer raw SQL or lightweight wrappers.

### Graph Rules
- Nodes represent entities.
- Edges represent relationships.
- Use integer IDs.
- Keep queries simple and efficient.

---

## 11. Git & Commit Style

Commit format:
type(scope): message

Types:
- feat — new feature
- fix — bug fix
- refactor — code restructuring
- docs — documentation
- style — formatting
- test — tests
- chore — maintenance

---

## 12. Code Formatting

- Use 4 spaces for indentation.
- Max line length: 100 characters.
- Use Black or Ruff for formatting (recommended).
- Avoid trailing whitespace.
- Keep imports sorted.

---

## 13. AI‑Friendly Conventions

To support AI agents:

- Keep functions small and focused.
- Avoid hidden side effects.
- Prefer explicit over implicit behavior.
- Write descriptive docstrings.
- Use clear, predictable naming.
- Avoid clever code; prefer readable code.
- Keep modules and classes discoverable by name.

---

## 14. Summary

This code style guide ensures:

- clarity
- consistency
- maintainability
- AI‑friendliness
- long‑term stability

It is suitable for any modern Python project.
