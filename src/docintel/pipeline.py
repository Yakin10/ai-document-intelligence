from docintel.ingestion import extract_text_from_pdf
from docintel.chunking import split_text_into_chunks
from docintel.retrieval import retrieve_relevant_chunks
from docintel.answering import generate_answer
from pathlib import Path

def process_pdf(file_path: str | Path, chunk_size: int, overlap: int) -> list[dict]:
    extracted_text = extract_text_from_pdf(file_path)
    chunked_text = split_text_into_chunks(extracted_text, chunk_size, overlap)

    return chunked_text

def retrieve_from_pdf(file_path: str | Path, query: str, chunk_size: int, overlap: int, top_k: int) -> list[dict]:
    chunked_text = process_pdf(file_path=file_path, chunk_size=chunk_size, overlap=overlap)

    ranked_chunks = retrieve_relevant_chunks(chunked_text=chunked_text, query=query, top_k=top_k)

    return ranked_chunks

def answer_question_from_pdf(file_path: str | Path, query: str, chunk_size: int, overlap: int, top_k: int) -> dict:
    ranked_chunks = retrieve_from_pdf(file_path=file_path, query=query, chunk_size=chunk_size, overlap=overlap, top_k=top_k)

    answer = generate_answer(relevant_chunks=ranked_chunks, query=query)

    return answer