from pathlib import Path
from fastapi import HTTPException
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService


class RetrievalService:
    def __init__(self):
        db_directory = Path("chroma_db")
        self.embedding = EmbeddingService()
        self.vector_store = VectorStoreService(db_directory)
    
    
    def retrieve(self, question: str, top_k: int = 5):
        if not question.strip():
            raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
            )
        query_vector = self.embedding.embed_query(question)
        results = self.vector_store.search_chunks([query_vector],top_k)
        return results
