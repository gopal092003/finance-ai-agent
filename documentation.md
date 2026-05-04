# 🧠 Technical Documentation — Finance AI Agent System

---

## 1. Overview

This system is a **modular AI architecture** combining:

* Multi-agent orchestration
* Retrieval-Augmented Generation (RAG)
* Financial analytics engine

The goal is to create a **scalable, extensible finance assistant**.

---

## 2. High-Level Architecture

```
Client → API → Orchestrator → Agents → Services → Data/RAG → LLM
```

---

## 3. RAG Pipeline

### Flow

1. Document ingestion
2. Cleaning + chunking
3. Embedding generation
4. FAISS storage
5. Query → embedding → similarity search
6. Retrieved context → LLM

### Components

| Component | File             |
| --------- | ---------------- |
| Embedder  | `hf_embedder.py` |
| Store     | `faiss_store.py` |
| Chunking  | `chunker.py`     |
| Retrieval | `retrieve.py`    |

---

## 4. Multi-Agent System

### Architecture

```
Planner → Executor → Agents
```

### Flow

1. Planner decides sequence
2. Executor runs agents
3. Output passed between agents

---

### Agents

#### Research Agent

* Uses RAG
* Retrieves relevant context
* Optional LLM summarization

#### Finance Agent

* Loads transactions/invoices
* Computes:

  * Cashflow
  * Expenses
  * Overdue invoices

#### Editor Agent

* Generates structured report
* Formats output
* Optional LLM refinement

---

## 5. Data Flow

```
Upload → Parse → Store → RAG → Agents → Report
```

---

## 6. LLM Layer

### Providers

| Provider    | Usage              |
| ----------- | ------------------ |
| Groq        | Primary (free API) |
| Ollama      | Local fallback     |
| HuggingFace | Optional           |

### Abstraction

All providers implement:

```
BaseLLM.generate()
```

---

## 7. Storage Strategy

* JSON-based repositories
* Located in `/data/processed`
* No database (by design for $0 cost)

---

## 8. Services Layer

Handles business logic:

| Service | Responsibility            |
| ------- | ------------------------- |
| finance | metrics, cashflow         |
| report  | report generation         |
| data    | loading + transformations |

---

## 9. Guardrails

Implemented via:

* Validation checks
* Structured output enforcement
* Basic hallucination detection

---

## 10. API Layer

FastAPI-based:

* Dependency injection for LLM
* Modular routing
* Schema validation

---

## 11. Deployment Architecture

### Local

* Python + FastAPI
* FAISS (local)

### Docker

* Single container
* Volume-mounted data

---

## 12. Design Decisions

### Why JSON instead of DB?

* Zero cost
* Simplicity
* Easy debugging

### Why FAISS?

* Local vector DB
* No external dependency

### Why multi-agent?

* Separation of concerns
* Scalable architecture

---

## 13. Trade-offs

| Decision      | Trade-off         |
| ------------- | ----------------- |
| Free LLMs     | Lower accuracy    |
| No DB         | Not scalable      |
| Sync workflow | Slower under load |

---

## 14. Future Enhancements

* Distributed agents
* Async execution (Celery / Kafka)
* Database integration
* Better prompt engineering
* Financial forecasting ML models

---

## 15. Conclusion

This system demonstrates:

* Real-world AI architecture
* Modular engineering practices
* Cost-efficient design

It is built to be:

✔ Extensible
✔ Understandable
✔ Deployable
