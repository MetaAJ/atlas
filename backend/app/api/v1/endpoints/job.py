from fastapi import APIRouter, UploadFile
from app.services.job_service import JobService
from app.schemas.job_upload_request import JobUploadRequest
from app.schemas.job_upload_response import JobUploadResponse

router = APIRouter(
    prefix="/job",
    tags=["job"]
)


@router.post("/upload",response_model=JobUploadResponse)
async def upload_job_request(request: JobUploadRequest):
    job_upload = JobService()
    return await job_upload.upload_job(
        title=request.title,
        description=request.description
    )
