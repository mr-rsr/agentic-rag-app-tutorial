import faiss
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_community.vectorstores import FAISS
from app.services.models import get_embeddings

class VectorStoreService:
    def __init__(self):
        embeddings = get_embeddings()
        embedding_dim = len(embeddings.embed_query("hello world"))
        index = faiss.IndexFlatL2(embedding_dim)
        self.vector_store = FAISS(
            embedding_function=embeddings,
            index=index,
            docstore=InMemoryDocstore(),
            index_to_docstore_id={},
        )
    
    def add_documents(self, documents):
        return self.vector_store.add_documents(documents=documents)
    
    def similarity_search(self, query, k=2):
        return self.vector_store.similarity_search(query, k=k)

vector_store_service = VectorStoreService()
