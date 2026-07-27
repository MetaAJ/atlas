from langchain_text_splitters import RecursiveCharacterTextSplitter

class ChunkingService:
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=100
            )
    
    
    def create_chunks(self, text: str) -> list[str]:
        return self.text_splitter.split_text(text)
        