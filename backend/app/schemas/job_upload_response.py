from pydantic import BaseModel

class JobUploadResponse(BaseModel):
    job_id: str
    title: str
    status: str
