from pydantic import BaseModel

class Source(BaseModel):
    filename: str
    chunk_index: int


class QueryResponse(BaseModel):
    answer: str
    sources: list[Source]