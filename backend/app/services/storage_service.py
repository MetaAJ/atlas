from pathlib import Path
import uuid


class StorageService:
    def __init__(self, upload_directory: Path) -> None:
        self.upload_directory = upload_directory
        
    
    def save_file(self, content: bytes, filename: str) -> dict[str, str | int | Path]:
        self.upload_directory.mkdir(parents=True, exist_ok=True)
        size = len(content)
        extension = Path(filename).suffix
        new_filename = str(uuid.uuid4()) + extension
        destination = self.upload_directory/new_filename
        destination.write_bytes(content)
        return {
            "filename" : filename,
            "stored_filename" : new_filename,
            "filepath" : destination,
            "size" : size
        }
        
    