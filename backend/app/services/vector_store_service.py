import chromadb
from pathlib import Path

class VectorStoreService:
    def __init__(self, db_directory: Path, collection_name: str):
        self.db_directory = db_directory
        self.db_directory.mkdir(parents=True, exist_ok=True)
        self.chroma_client = chromadb.PersistentClient(path=self.db_directory)
        self.collection = self.chroma_client.get_or_create_collection(name=collection_name)
    
    
    def add_chunks(self, ids: list[str], embeddings: list[list[float]], documents: list[str], metadata: list[dict]) -> None:
        self.collection.add(ids=ids,
                       embeddings=embeddings,
                       documents=documents,
                       metadatas=metadata
                       )
        
        
    def search_chunks(self, query_embeddings: list[list[float]], top_k: int, filter: dict | None = None):
        return self.collection.query(query_embeddings=query_embeddings,
                              n_results=top_k,
                              where=filter
                              )
