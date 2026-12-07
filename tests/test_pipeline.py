import pytest
from unittest.mock import patch
from reportlab.pdfgen import canvas
from docintel.pipeline import process_pdf, retrieve_from_pdf, answer_question_from_pdf

def test_process_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    pdf = canvas.Canvas(str(pdf_path))
    pdf.drawString(100, 750, "ABCDEFGHIJ")
    pdf.save()

    chunked_text = process_pdf(file_path=pdf_path, chunk_size=3, overlap=1)

    assert chunked_text == [
        {"page_number":1, "text":"ABC"},
        {"page_number":1, "text":"CDE"},
        {"page_number":1, "text":"EFG"},
        {"page_number":1, "text":"GHI"},
        {"page_number":1, "text":"IJ"}
    ]

def test_retrieve_from_pdf():
    with patch("docintel.pipeline.process_pdf") as mock_process:
        with patch("docintel.pipeline.retrieve_relevant_chunks") as mock_retrieve:
            mock_process.return_value = [
                {"page_number":1,"text":"Machine learning uses data."}, 
                {"page_number":2,"text":"FastAPI serves models."}]
            mock_retrieve.return_value = [{"page_number":2, "text":"FastAPI serves models."}]
            result = retrieve_from_pdf(file_path="sample.pdf", query= "How can I serve a model?", chunk_size=100, overlap=10, top_k=1)

            assert result == [{"page_number":2, "text":"FastAPI serves models."}]
            
            mock_process.assert_called_once()
            mock_process.assert_called_once_with(file_path="sample.pdf", chunk_size=100, overlap=10)
            
            mock_retrieve.assert_called_once()
            mock_retrieve.assert_called_once_with(chunked_text=[
                {"page_number":1,"text":"Machine learning uses data."}, 
                {"page_number":2,"text":"FastAPI serves models."}], 
                query="How can I serve a model?", 
                top_k=1)

def test_answer_question_from_pdf(tmp_path):
    pdf_path = tmp_path / "sample.pdf"

    with patch("docintel.pipeline.retrieve_from_pdf") as mock_retrieve:
        with patch("docintel.pipeline.generate_answer") as mock_generate_answer:
            mock_retrieve.return_value = [{"page_number":1, "text":"Relevant text A"}, {"page_number":2,"text":"Relevant text B"}]
            mock_generate_answer.return_value = {"answer":"Relevant text A\n\nRelevant text B", "sources":[1,2]}

            answer = answer_question_from_pdf(file_path=pdf_path, query="Relevant text", chunk_size=10, overlap=1, top_k=1)

            assert answer == {"answer":"Relevant text A\n\nRelevant text B", "sources":[1,2]}

            mock_retrieve.assert_called_once_with(file_path=pdf_path, query="Relevant text", chunk_size=10, overlap=1, top_k=1)
            mock_generate_answer.assert_called_once_with(relevant_chunks=[{"page_number":1, "text":"Relevant text A"}, {"page_number":2,"text":"Relevant text B"}], 
                                                         query="Relevant text")