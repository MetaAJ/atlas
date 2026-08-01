from pydantic import BaseModel

class ResumeUploadResponse(BaseModel):
    filename : str
    size : int
    preview : str
    resume_id : str
    status : str
