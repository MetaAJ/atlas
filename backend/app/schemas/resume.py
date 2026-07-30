from pydantic import BaseModel

class ResumeUploadResponse(BaseModel):
    filename : str
    size : int
    preview : str
    status : str
