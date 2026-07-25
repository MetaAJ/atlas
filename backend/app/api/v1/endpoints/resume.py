from fastapi import APIRouter, UploadFile
from app.services.resume_service import upload_resume
from app.schemas.resume import ResumeUploadResponse

router = APIRouter(
    prefix="/resume",
    tags=["resume"]
)


@router.post("/upload",response_model=ResumeUploadResponse)
async def upload_resume_request(file: UploadFile) -> ResumeUploadResponse:
    return await upload_resume(file)

