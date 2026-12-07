from fastapi.testclient import TestClient
from docintel.api import app
from unittest.mock import patch

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message":"AI Document Intelligence API is running", "status":"healthy"}

def test_ask_reject_non_pdf():
    response = client.post(
        "/ask", 
        files={"pdf_file": ("notes.txt", b"This is a text file", "text/plain")}, 
        data={"question": "Summarize this document"}
        )
    assert response.status_code == 400
    assert response.json()["detail"] == "File must be PDF"

def test_ask_reject_empty_pdf():
    response = client.post(
        "/ask",
        files={"pdf_file": ("empty.pdf", b"", "application/pdf")},
        data = {"question": "Summarize this document"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Uploaded PDF is empty."

def test_ask_with_valid_pdf():
    with patch("docintel.api.answer_question_from_pdf") as mock_answer_question:
        mock_answer_question.return_value = {"answer":"This document discusses machine learning.",
                                             "sources":[1]}
        response = client.post(
            "/ask",
            files={"pdf_file": ("sample.pdf", b"Sample PDF content", "application/pdf")},
            data={"question": "What does this document discuss?"}
        )

        assert response.status_code == 200
        assert response.json() == {"question":"What does this document discuss?", 
                                   "answer":"This document discusses machine learning.",
                                   "sources":[1]}
        mock_answer_question.assert_called_once()

def test_ask_rejects_corrupt_pdf():
    response = client.post(
        "/ask",
        files={"pdf_file": ("corrupted.pdf", b"This is not real pdf", "application/pdf")},
        data={"question": "Summarize this document"}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid or corrupted PDF file"