from pydantic import BaseModel

class QueryRequest(BaseModel):
    resume_id: str
    question: str
    top_k: int = 5
