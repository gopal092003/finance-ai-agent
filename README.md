# 💰 Finance AI Agent System (Multi-Agent + RAG)

A production-ready, modular **Finance AI Assistant** built using a **multi-agent architecture + Retrieval-Augmented Generation (RAG)** — designed to analyze financial data, process invoices, and generate actionable insights.

🔗 Repo: https://github.com/gopal092003/finance-ai-agent

---

## 🚀 What This Project Does

This system acts as an **AI-powered finance assistant** that can:

* 📂 Ingest financial documents (PDF, CSV)
* 🔍 Retrieve relevant context using RAG
* 📊 Analyze transactions and invoices
* 🤖 Run multiple specialized agents
* 📝 Generate structured financial reports
* 💡 Suggest actionable insights

---

## 🧠 Core Architecture

### 1. System Architecture Diagram

![System Architecture](docs/images/system_architecture.png)

---

### 2. RAG Pipeline Flow

![RAG Pipeline](docs/images/rag_pipeline.png)

---

### 3. Multi-Agent Workflow Diagram

![Agent Workflow](docs/images/agent_workflow.png)

---

### 4. Data Flow Diagram

![Data Flow](docs/images/data_flow.png)

---

## ⚙️ Tech Stack

| Layer     | Technology                            |
| --------- | ------------------------------------- |
| Backend   | FastAPI                               |
| LLM       | Groq (free) + Ollama (local fallback) |
| RAG       | FAISS + HuggingFace embeddings        |
| Agents    | Custom multi-agent system             |
| Parsing   | pdfplumber, PyMuPDF, pandas           |
| Storage   | Local JSON (zero cost)                |
| Container | Docker                                |

---

## 🧩 Project Structure

```
app/
├── agents/         # Multi-agent system
├── rag/            # RAG pipeline
├── llm/            # LLM integrations
├── services/       # Business logic
├── parsers/        # File parsing
├── api/            # FastAPI routes
```

---

## 🧠 Agents Overview

| Agent        | Responsibility                  |
| ------------ | ------------------------------- |
| Research     | Retrieve + summarize data (RAG) |
| Finance      | Perform financial analysis      |
| Editor       | Generate final reports          |
| Orchestrator | Plan + execute workflow         |

---

## 🔄 How It Works (Simple Flow)

1. Upload data (CSV/PDF)
2. Documents are processed and embedded
3. Query triggers agent workflow:

   * Research Agent → fetch context
   * Finance Agent → analyze data
   * Editor Agent → generate report
4. Output: structured financial insights

---

## 🛠️ Setup Instructions

### 1. Clone repo

```bash
git clone https://github.com/gopal092003/finance-ai-agent
cd finance-ai-agent
```

### 2. Setup environment

```bash
cp .env.example .env
```

Add your API key:

```
GROQ_API_KEY=your_key_here
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Load sample data

```bash
python scripts/data/load_sample_data.py
```

### 5. Run application

```bash
python run.py
```

### 6. API Docs

```
http://localhost:8000/docs
```

---

## 🐳 Run with Docker

```bash
docker-compose up --build
```

---

## 📡 API Endpoints

| Endpoint        | Description     |
| --------------- | --------------- |
| /api/v1/health  | Health check    |
| /api/v1/upload  | Upload files    |
| /api/v1/analyze | Run AI workflow |
| /api/v1/report  | Generate report |

---

## ⚠️ Limitations (Honest)

* No authentication (yet)
* Local JSON storage (not scalable)
* Sync execution (no async jobs)
* Free LLMs → limited accuracy vs GPT-4

---

## 💡 Future Improvements

* Add authentication & RBAC
* Replace JSON with database
* Add UI dashboard
* Streaming responses
* Better financial forecasting models

---

## 🤝 Contributing

Feel free to fork, improve, and submit PRs.
