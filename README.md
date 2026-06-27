# CortyxTower

CortyxTower ist ein **hybrider AI‑Orchestrator**, der Kontext, Memory, Routing, Multi‑Backend‑Inference, Agent‑Steuerung und Multi‑Output‑Workflows in einem skalierbaren System vereint.  
Ziel: Eine universelle KI‑Schicht für IDEs, Engines, GitHub‑Repos und Remote‑Workflows.

CortyxTower verbindet:
- lokale Modelle (Ollama, LM Studio)
- Cloud‑Modelle (OpenRouter, OpenAI‑kompatible APIs)
- Projekt‑Kontext (Dateien, Roadmap, Struktur)
- persistentes Memory
- Agenten‑Orchestrierung
- Multi‑Output‑DEMUX‑Routing
- Cluster‑Fähigkeit (zukünftig)

---

## 🚀 Features (aktueller Stand)

### ✔ Hybrid‑Routing
- Lokale Modelle → bevorzugt
- Cloud‑Fallback → automatisch
- Priorisierung & Modellwahl nach Task

### ✔ Kontext‑System
- Dateien laden
- Roadmap analysieren
- Projektstruktur erkennen
- Kontext‑Caching

### ✔ Memory‑Layer
- Projekt‑Memory (Architektur, Entscheidungen)
- User‑Memory (optional)
- automatische Memory‑Injection

### ✔ API‑Server
- FastAPI‑basiert
- `POST /ask`
- OpenAI‑kompatible Schnittstelle (für IDEs)

---

## 🧠 Vision

CortyxTower soll ein vollständiger **AI‑Überagent** werden:

- Multi‑Agent‑Orchestrierung  
- Tool‑Registry  
- Workflow‑Engine  
- Context‑Graph  
- Memory‑Graph  
- Cluster‑Modus  
- Code‑Interpreter  
- IDE‑Integration  
- GitHub‑Integration  

---

## 📂 Projektstruktur (v0.1)

