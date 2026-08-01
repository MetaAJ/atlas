import uuid
from pathlib import Path
from fastapi import HTTPException
from app.services.chunking_service import ChunkingService
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService
from app.schemas.job_upload_response import JobUploadResponse

class JobService:
    def __init__(self):
        db_directory = Path("chroma_db")
        self.chunking = ChunkingService()
        self.embedding = EmbeddingService()
        self.vector_store = VectorStoreService(db_directory, "job_embeddings")
    
    async def upload_job(self, title: str, description: str) -> JobUploadResponse:
        if not title.strip():
            raise HTTPException(
                status_code=400,
                detail="Job title cannot be empty."
            )

        if not description.strip():
            raise HTTPException(
                status_code=400,
                detail="Job description cannot be empty."
            )
        
        content = f"{title}\n\n{description}"
            
        chunks = self.chunking.create_chunks(content)
        embed_vectors = self.embedding.embed_chunks(chunks)

        job_id = str(uuid.uuid4())
        ids, metadata = [], []
        for i, _ in enumerate(chunks):
                    ids.append(
                            f"{job_id}_{i}"
                            )
                    metadata.append(
                            {
                                    "job_id": job_id,
                                    "title" : title,
                                    "chunk_index": i
                                    }
                            )
                    
        self.vector_store.add_chunks(ids, embed_vectors, chunks, metadata)
        
        return JobUploadResponse(
            job_id=job_id,
            title=title,
            status="success"
        )
