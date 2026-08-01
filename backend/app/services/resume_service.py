from pathlib import Path
from fastapi import HTTPException, UploadFile
from app.services.storage_service import StorageService
from app.services.parser_service import ParserService
from app.services.chunking_service import ChunkingService
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import VectorStoreService


async def upload_resume(file: UploadFile) -> dict[str, str | int]:
    content = await file.read()
    filename = file.filename
    if not len(content):
            raise HTTPException(
                    status_code=400, 
                    detail="File is empty"
                    )

    if Path(filename).suffix.lower() != ".pdf":
            raise HTTPException(
                    status_code=400, 
                    detail="File is not a PDF"
                    )

    uploads = Path("uploads")
    storage = StorageService(uploads)
    storage_metadata = storage.save_file(content, filename)
    
    parser = ParserService()
    parsed_text = parser.extract_text(storage_metadata["filepath"])
    
    chunking = ChunkingService()
    chunks = chunking.create_chunks(parsed_text)
    
    embedding = EmbeddingService()
    embed_vectors = embedding.embed_chunks(chunks)
    
    
    db_directory = Path("chroma_db")
    ids, metadata = [], []
    for i, _ in enumerate(chunks):
            ids.append(
                    f'{storage_metadata["resume_id"]}_{i}'
                    )
            metadata.append(
                    {
                            "resume_id": storage_metadata["resume_id"],
                            "filename": storage_metadata["filename"],
                            "chunk_index": i
                            }
                    )
            
    vector_store = VectorStoreService(db_directory, "resume_embeddings")
    vector_store.add_chunks(ids, embed_vectors, chunks, metadata)
            
    
    return {
        "filename" : storage_metadata["filename"],
        "size" : storage_metadata["size"],
        "preview" : parsed_text[:300],
        "resume_id": storage_metadata["resume_id"],
        "status" : "success"
    }
