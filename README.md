# RAG Agent FastAPI Backend

Modular FastAPI backend for RAG agent with web scraping, vector storage, and multiple tools.

## Structure
```
app/
├── config/
│   └── settings.py          # Configuration and environment variables
├── models/
│   └── schemas.py           # Pydantic models
├── services/
│   ├── agent.py             # Agent service
│   ├── document_loader.py   # Document loading and splitting
│   ├── models.py            # LLM and embeddings models
│   ├── tools.py             # Agent tools (RAG, weather, web search)
│   └── vector_store.py      # FAISS vector store
└── main.py                  # FastAPI application
```

## Features

- **RAG (Retrieval Augmented Generation)** - Retrieves context from web-scraped documents
- **Web Search** - DuckDuckGo integration for real-time web searches
- **Weather Tool** - Mock weather information
- **Vector Store** - FAISS for efficient similarity search
- **AWS Bedrock** - Claude Haiku LLM and Titan embeddings

## Setup

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file:
```bash
cp .env.example .env
```

4. Add your AWS credentials to `.env`:
```
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_DEFAULT_REGION=ap-south-1
```

## Run

```bash
uvicorn app.main:app --reload
```

API will be available at `http://localhost:8000`

## API Endpoints

### POST /query
Query the agent with natural language.

**Request:**
```json
{
  "query": "What is task decomposition?"
}
```

**Response:**
```json
{
  "response": "Task decomposition is..."
}
```

### GET /health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## Example Requests

**Using curl:**
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "What is task decomposition?"}'
```

**Using Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/query",
    json={"query": "Today's top headline"}
)
print(response.json())
```

## Architecture Patterns

- **Singleton Pattern** - Single instances of expensive models (LLM, embeddings)
- **Factory Pattern** - Centralized model creation
- **Service Layer** - Business logic separated from API layer
- **Repository Pattern** - Data access abstraction
- **Dependency Injection** - Loose coupling between components
