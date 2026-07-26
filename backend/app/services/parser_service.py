import pymupdf
from pathlib import Path

class ParserService:    
    def extract_text(self, filepath: Path) -> str:
        pages: list[str] = []
        
        with pymupdf.open(filepath) as doc:
            for page in doc:
                pages.append(page.get_text())
                
        return "".join(pages)
    