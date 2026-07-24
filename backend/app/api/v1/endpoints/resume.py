from fastapi import APIRouter, UploadFile
from app.services.resume_service import upload_resume

router = APIRouter(
    prefix="/resume",
    tags=["resume"]
)


@router.post("/upload")
async def upload_resume_request(file: UploadFile) -> dict[str | None , str]:
    result = upload_resume(file)
    return result
