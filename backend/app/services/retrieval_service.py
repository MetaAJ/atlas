from pathlib import Path
from fastapi import HTTPException
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService
from app.services.llm_service import LLMService
from app.schemas.query_response import Source,QueryResponse


class RetrievalService:
    def __init__(self):
        db_directory = Path("chroma_db")
        self.embedding = EmbeddingService()
        self.vector_store = VectorStoreService(db_directory)
        self.llm = LLMService()
    
    
    def retrieve(self, resume_id: str, question: str, top_k: int = 5) -> QueryResponse:
        if not question.strip():
            raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
            )
        query_vector = self.embedding.embed_query(question)
        results = self.vector_store.search_chunks([query_vector],top_k,filter={"resume_id":resume_id})
        
        if not results["documents"] or not results["documents"][0]:
            raise HTTPException(
                status_code=404,
                detail="No relevant resume content found."
            )
                
        documents = results["documents"][0]
            
        context = "\n\n".join(documents)
        answer = self.llm.generate_answer(question,context)
        
        sources = []
        for metadata in results["metadatas"][0]:
            sources.append(
                Source(
                    filename=metadata["filename"],
                    chunk_index=metadata["chunk_index"]
                    )
            )
        
        return QueryResponse(
            answer=answer,
            sources=sources
        )