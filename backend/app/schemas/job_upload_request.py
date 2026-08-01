from pydantic import BaseModel

class JobUploadRequest(BaseModel):
    title: str
    description: str
