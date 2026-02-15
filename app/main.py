from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.models.schemas import QueryRequest, QueryResponse
from app.services.agent import agent_service
from app.services.document_loader import load_and_split_documents
from app.services.vector_store import vector_store_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    docs = load_and_split_documents("https://lilianweng.github.io/posts/2023-06-23-agent/")
    vector_store_service.add_documents(docs)
    yield

app = FastAPI(title="RAG Agent API", lifespan=lifespan)

@app.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    response = agent_service.query(request.query)
    return QueryResponse(response=response)

@app.get("/health")
async def health():
    return {"status": "healthy"}
