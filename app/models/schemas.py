from pydantic import BaseModel
from typing import Optional

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

class IngestRequest(BaseModel):
    url: Optional[str] = None
    use_pdf_folder: bool = False

class IngestResponse(BaseModel):
    chunks_added: int
    sources: list[str]
