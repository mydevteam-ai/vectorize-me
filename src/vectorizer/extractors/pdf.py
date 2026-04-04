from pathlib import Path
from pypdf import PdfReader


def extract(file_path: Path) -> str:
    reader = PdfReader(file_path)
    pages = [page.extract_text() for page in reader.pages]
    return '\n\n'.join(p for p in pages if p)
