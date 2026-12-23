"""Turn an uploaded PDF, DOCX or TXT file into plain text."""
import io
from pathlib import Path

from docx import Document
from pypdf import PdfReader

MAX_BYTES = 5 * 1024 * 1024
SUPPORTED = {".pdf", ".docx", ".txt"}


def extract_text(filename: str, data: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix not in SUPPORTED:
        raise ValueError("Please upload a PDF, DOCX or TXT file.")
    if len(data) > MAX_BYTES:
        raise ValueError("The file is larger than 5 MB.")

    try:
        if suffix == ".pdf":
            pages = [page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages]
            text = "\n".join(pages)
        elif suffix == ".docx":
            document = Document(io.BytesIO(data))
            parts = [p.text for p in document.paragraphs]
            for table in document.tables:
                for row in table.rows:
                    parts.append(" | ".join(cell.text for cell in row.cells))
            text = "\n".join(parts)
        else:
            text = data.decode("utf-8", errors="replace")
    except Exception as exc:
        raise ValueError("This file could not be read. It may be damaged or password-protected.") from exc

    if not text.strip():
        raise ValueError("No text found. Scanned documents need OCR, which this demo does not do.")
    return text
