from fastapi import APIRouter
from app.services.retrieval_service import RetrievalService
from app.schemas.query_request import QueryRequest

router = APIRouter(
    prefix="/query",
    tags=["query"]
)


@router.post("/")
async def query_request(request: QueryRequest):
    retriever = RetrievalService()
    return retriever.retrieve(request.question, request.top_k)
