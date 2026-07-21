# Finance AI Agent System

A modular AI assistant for financial document analysis built with a multi-agent architecture and Retrieval-Augmented Generation (RAG). The system processes invoices and financial documents, retrieves relevant context, performs financial analysis, and generates structured reports through coordinated AI agents.

---

## Overview

This project demonstrates how multi-agent systems and Retrieval-Augmented Generation can be combined to automate financial document analysis. It supports document ingestion, semantic retrieval, agent-based reasoning, and report generation through a modular architecture that can be extended with additional agents or data sources.

---

## Features

- Multi-agent workflow for financial analysis
- Retrieval-Augmented Generation (RAG)
- PDF and CSV document processing
- Semantic search using vector embeddings
- Automated financial report generation
- Modular and extensible architecture
- FastAPI REST API
- Docker support

---

## System Architecture

The platform is organized into independent components responsible for document processing, retrieval, reasoning, and report generation.

<p align="center">
  <img src="docs/images/system_architecture.png" alt="System Architecture" width="900"/>
</p>

---

## RAG Pipeline

Documents are parsed, converted into embeddings, indexed, and retrieved to provide relevant context for the language model.

<p align="center">
  <img src="docs/images/rag_pipeline.png" alt="RAG Pipeline" width="900"/>
</p>

---

## Multi-Agent Workflow

The application coordinates specialized agents to complete complex financial analysis tasks.

<p align="center">
  <img src="docs/images/agent_workflow.png" alt="Multi-Agent Workflow" width="900"/>
</p>

The workflow consists of:

1. Retrieve relevant financial context.
2. Analyze transactions and documents.
3. Generate structured reports.
4. Return actionable insights.

---

## Data Flow

The following diagram illustrates how data moves through the system from document upload to report generation.

<p align="center">
  <img src="docs/images/data_flow.png" alt="Data Flow" width="900"/>
</p>

---

## Technology Stack

### Backend

- Python
- FastAPI

### Language Models

- Groq API
- Ollama (local fallback)

### Retrieval

- FAISS
- Hugging Face Embeddings

### Document Processing

- pdfplumber
- PyMuPDF
- Pandas

### Storage

- Local JSON

### Infrastructure

- Docker

---

## Project Structure

```
app/
├── agents/          # Multi-agent workflow
├── api/             # FastAPI routes
├── llm/             # LLM integrations
├── parsers/         # Document parsing
├── rag/             # Retrieval pipeline
└── services/        # Business logic
```

---

## Agent Architecture

| Agent | Responsibility |
|--------|----------------|
| Orchestrator | Coordinates the workflow |
| Research | Retrieves relevant context using RAG |
| Finance | Performs financial analysis |
| Editor | Generates the final report |

---

## Workflow

1. Upload financial documents (PDF or CSV).
2. Extract and preprocess document content.
3. Generate vector embeddings.
4. Retrieve relevant information using RAG.
5. Execute the multi-agent workflow.
6. Generate a structured financial report.

---

## Installation

Clone the repository:

```
git clone https://github.com/gopal092003/finance-ai-agent

cd finance-ai-agent
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Configuration

Copy the example environment file:

```
cp .env.example .env
```

Configure your API key:

```env
GROQ_API_KEY=your_api_key
```

---

## Running the Application

Load the sample dataset:

```
python scripts/data/load_sample_data.py
```

Start the application:

```
python run.py
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## Docker

Build and run the project using Docker Compose:

```
docker-compose up --build
```

---

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/api/v1/health` | Health check |
| `/api/v1/upload` | Upload financial documents |
| `/api/v1/analyze` | Execute the analysis workflow |
| `/api/v1/report` | Generate structured reports |

---

## Current Limitations

- Local JSON storage
- No authentication
- Synchronous execution
- Depends on external LLM APIs for inference

---

## Future Improvements

- Authentication and role-based access control
- Database integration
- Asynchronous task processing
- Streaming responses
- Financial forecasting modules
- Web dashboard

---

## Author

**Gopal Gupta**

GitHub: https://github.com/gopal092003

---

## License

This project is licensed under the MIT License.
