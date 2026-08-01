from fastapi import APIRouter
from app.api.v1.endpoints.resume import router as resume_router
from app.api.v1.endpoints.query import router as query_router
from app.api.v1.endpoints.job import router as job_router

api_router = APIRouter()
api_router.include_router(resume_router)
api_router.include_router(query_router)
api_router.include_router(job_router)