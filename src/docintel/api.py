from fastapi import FastAPI, Form, UploadFile, File, HTTPException
from docintel.pipeline import answer_question_from_pdf
import tempfile
from pathlib import Path
from pypdf.errors import PdfReadError


app = FastAPI(
    title="AI Document Intelligence",
    description= "Find relevant answers from PDF documents",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message":"AI Document Intelligence API is running", "status":"healthy"}

@app.post("/ask")
async def ask_pdf(pdf_file:UploadFile = File(...), question:str = Form(...)):
    if not pdf_file.filename or not pdf_file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="File must be PDF"
        )
    file_content = await pdf_file.read()
    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded PDF is empty."
        )

    temp_file_path = None
    try:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as temp_file:
            temp_file.write(file_content)
            temp_file_path = Path(temp_file.name)
        answer = answer_question_from_pdf(file_path=temp_file_path, query=question, chunk_size=500, overlap=50, top_k=3)
    except PdfReadError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF file"
        )
    finally:
        if temp_file_path is not None:
            temp_file_path.unlink(missing_ok=True)

    return {
        "question" : question,
        "answer" : answer["answer"],
        "sources" : answer["sources"]
    }