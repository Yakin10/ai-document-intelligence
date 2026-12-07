from pathlib import Path
from pypdf import PdfReader

def extract_text_from_pdf(file_path: str | Path) -> list[dict]:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not available in {path}.")
    if not path.is_file():
        raise ValueError("File path must point to a file.")
    if path.suffix.lower() != ".pdf":
        raise ValueError("File must be PDF.")
    reader = PdfReader(path)
    page_texts = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            text = text.strip()
        if text and text.strip():
            page_texts.append({
                "page_number":page_number,
                "text":text
            })
    return page_texts
    