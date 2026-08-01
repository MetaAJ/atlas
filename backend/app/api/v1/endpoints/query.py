from fastapi import APIRouter
from app.services.retrieval_service import RetrievalService
from app.schemas.query_request import QueryRequest
from app.schemas.query_response import QueryResponse

router = APIRouter(
    prefix="/query",
    tags=["query"]
)


@router.post("/",response_model=QueryResponse)
async def query_request(request: QueryRequest):
    retriever = RetrievalService()
    return retriever.retrieve(
        resume_id=request.resume_id,
        question=request.question,
        top_k=request.top_k
    )
