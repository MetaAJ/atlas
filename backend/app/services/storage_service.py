from pathlib import Path
import uuid


class StorageService:
    def __init__(self, upload_directory: Path) -> None:
        self.upload_directory = upload_directory
        self.upload_directory.mkdir(parents=True, exist_ok=True)
        
    
    def save_file(self, content: bytes, filename: str) -> dict[str, str | int | Path]:
        size = len(content)
        extension = Path(filename).suffix
        resume_id = str(uuid.uuid4())
        new_filename = f"{resume_id}{extension}"
        destination = self.upload_directory/new_filename
        destination.write_bytes(content)
        return {
            "resume_id" : resume_id,
            "filename" : filename,
            "stored_filename" : new_filename,
            "filepath" : destination,
            "size" : size
        }
        
    