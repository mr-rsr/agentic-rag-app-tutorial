from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from app.models.schemas import QueryRequest, QueryResponse, IngestRequest, IngestResponse
from app.services.agent import agent_service
from app.services.document_loader import load_from_url, load_from_pdf_folder
from app.services.vector_store import vector_store_service

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(title="RAG Agent API", lifespan=lifespan)

@app.post("/ingest", response_model=IngestResponse)
async def ingest(request: IngestRequest):
    if not request.url and not request.use_pdf_folder:
        raise HTTPException(status_code=400, detail="Provide a url or set use_pdf_folder=true")
    docs = []
    sources = []
    if request.url:
        docs += load_from_url(request.url)
        sources.append(request.url)
    if request.use_pdf_folder:
        pdf_docs = load_from_pdf_folder()
        docs += pdf_docs
        sources.append("pdf_folder")
    vector_store_service.add_documents(docs)
    return IngestResponse(chunks_added=len(docs), sources=sources)

@app.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    response = agent_service.query(request.query)
    return QueryResponse(response=response)

@app.get("/health")
async def health():
    return {"status": "healthy"}
