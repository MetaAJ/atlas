from sentence_transformers import SentenceTransformer

class EmbeddingService:
    def __init__(self):
        self.model = SentenceTransformer('BAAI/bge-small-en-v1.5')
    
    def embed_chunks(self, chunks: list[str]) -> list[list[float]]:
        embeddings = self.model.encode(chunks, normalize_embeddings=True)
        return embeddings.tolist()

    def embed_query(self, question: str) -> list[float]:
        embeddings = self.model.encode(question, normalize_embeddings=True)
        return embeddings.tolist()
