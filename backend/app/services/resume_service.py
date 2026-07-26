from pathlib import Path
from fastapi import HTTPException
from app.services.storage_service import StorageService
from app.services.parser_service import ParserService

async def upload_resume(file) -> dict[str, str | int]:
    content = await file.read()
    filename = file.filename
    if not len(content):
            raise HTTPException(status_code=400, detail="File is empty")

    if Path(filename).suffix.lower() != ".pdf":
            raise HTTPException(status_code=400, detail="File is not a PDF")

    uploads = Path("uploads")
    storage = StorageService(uploads)
    storage_metadata = storage.save_file(content, filename)
    
    parser = ParserService()
    parsed_text = parser.extract_text(storage_metadata["filepath"])
    
    return {
        "filename" : storage_metadata["filename"],
        "size" : storage_metadata["size"],
        "preview" : parsed_text[:300],
        "status" : "success"
    }