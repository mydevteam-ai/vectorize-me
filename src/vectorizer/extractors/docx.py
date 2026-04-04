from pathlib import Path
from docx import Document


def extract(file_path: Path) -> str:
    doc = Document(file_path)
    return '\n\n'.join(p.text for p in doc.paragraphs if p.text.strip())
