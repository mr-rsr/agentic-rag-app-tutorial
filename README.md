# RAG Agent FastAPI Backend

Modular FastAPI backend for RAG agent with web scraping, PDF ingestion, vector storage, and multiple tools.

## Structure
```
app/
├── config/
│   └── settings.py          # Configuration and environment variables
├── models/
│   └── schemas.py           # Pydantic models
├── services/
│   ├── agent.py             # Agent service
│   ├── document_loader.py   # Document loading and splitting (URL + PDF)
│   ├── models.py            # LLM and embeddings models
│   ├── tools.py             # Agent tools (RAG, weather, web search)
│   └── vector_store.py      # FAISS vector store
└── main.py                  # FastAPI application
pdf_docs/                    # Drop PDF files here for ingestion
RAG-LAB.ipynb                # Jupyter notebook for experimentation
```

## Features

- **RAG (Retrieval Augmented Generation)** - Retrieves context from ingested documents
- **PDF Ingestion** - Load and index PDF files from the `pdf_docs/` folder
- **Web Scraping** - Ingest content from any URL
- **Web Search** - DuckDuckGo integration for real-time web searches
- **Weather Tool** - Mock weather information
- **Vector Store** - FAISS for efficient similarity search
- **AWS Bedrock** - Claude Haiku LLM and Titan embeddings
- **Google Gemini** - Optional Gemini LLM support

## Setup

1. Create virtual environment:
```bash
python -m venv rag-venv
rag-venv\Scripts\activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Add your credentials to `.env`:
```
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=ap-south-1
GEMINI_API_KEY=your_gemini_api_key
PDF_DOCS_FOLDER=pdf_docs
```

## Run

```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`

## API Endpoints

### POST /ingest
Ingest documents into the vector store from a URL or the PDF folder.

**Request:**
```json
{ "url": "https://example.com/article", "use_pdf_folder": false }
```

**Response:**
```json
{ "chunks_added": 42, "sources": ["https://example.com/article"] }
```

### POST /query
Query the agent with natural language.

**Request:**
```json
{ "query": "What is task decomposition?" }
```

**Response:**
```json
{ "response": "Task decomposition is..." }
```

### GET /health
Health check endpoint.

**Response:**
```json
{ "status": "healthy" }
```

## Example Requests

**Ingest a URL:**
```bash
curl -X POST "http://localhost:8000/ingest" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://lilianweng.github.io/posts/2023-06-23-agent/"}'
```

**Ingest PDFs from folder:**
```bash
curl -X POST "http://localhost:8000/ingest" \
  -H "Content-Type: application/json" \
  -d '{"use_pdf_folder": true}'
```

**Query the agent:**
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "What is task decomposition?"}'
```

**Using Python:**
```python
import requests

requests.post("http://localhost:8000/ingest", json={"url": "https://example.com"})
response = requests.post("http://localhost:8000/query", json={"query": "Today's top headline"})
print(response.json())
```

## Architecture Patterns

- **Singleton Pattern** - Single instances of expensive models (LLM, embeddings)
- **Factory Pattern** - Centralized model creation
- **Service Layer** - Business logic separated from API layer
- **Repository Pattern** - Data access abstraction
- **Dependency Injection** - Loose coupling between components
