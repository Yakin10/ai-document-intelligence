import pytest
from pypdf import PdfWriter
from docintel.ingestion import extract_text_from_pdf
from reportlab.pdfgen import canvas

def test_missing_file(tmp_path):
    missing_pdf = tmp_path / "missing.pdf"
    with pytest.raises(FileNotFoundError):
        extract_text_from_pdf(missing_pdf)

def test_invalid_file_extension(tmp_path):
    invalid_file = tmp_path / "note.txt"
    invalid_file.write_text("This is not pdf")
    with pytest.raises(ValueError):
        extract_text_from_pdf(invalid_file)

def test_extract_text_from_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    pdf = canvas.Canvas(str(pdf_path))
    pdf.drawString(100, 750, "Hello document intelligence")
    pdf.save()

    extracted_text = extract_text_from_pdf(pdf_path)

    assert [{"page_number":1, "text":"Hello document intelligence"}] == extracted_text

def test_directory_path_raises_error(tmp_path):
    directory = tmp_path / "folder.pdf"
    directory.mkdir()

    with pytest.raises(ValueError, match="File path must point to a file."):
        extract_text_from_pdf(directory)

def test_uppercase_pdf_extension(tmp_path):
    pdf_path = tmp_path / "sample.PDF"
    pdf = canvas.Canvas(str(pdf_path))
    pdf.drawString(100, 750, "Uppercase extension works")
    pdf.save()

    extracted_text = extract_text_from_pdf(pdf_path)

    assert [{"page_number":1, "text":"Uppercase extension works"}] == extracted_text