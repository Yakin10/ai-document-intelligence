from docintel.retrieval import retrieve_relevant_chunks
import pytest

def test_retrival():

    chunked_text = [
        {"page_number":1, "text":"Machine learning models learn patterns from data."},
        {"page_number":2, "text":"FastAPI exposes models through HTTP endpoints."},
        {"page_number":3, "text":"Precision and recall measure model performance."},
    ]
    revelant_chunks = retrieve_relevant_chunks(chunked_text=chunked_text, query="How can I expose a model through an API?", top_k=1)

    assert [{"page_number":2, "text":"FastAPI exposes models through HTTP endpoints."}] == revelant_chunks

def test_top_retrieval():
    chunked_text = [
        {"page_number":1, "text":"Machine learning models learn patterns from data."},
        {"page_number":2, "text":"FastAPI exposes models through HTTP endpoints."},
        {"page_number":3, "text":"Precision and recall measure model performance."},
    ]
    revelant_chunks = retrieve_relevant_chunks(chunked_text=chunked_text, query="model performance precision recall", top_k=2)

    assert len(revelant_chunks) == 1
    assert {"page_number":3, "text":"Precision and recall measure model performance."} == revelant_chunks[0]

def test_empty_chunk_list():
    with pytest.raises(ValueError, match="No chunk Provided"):
        retrieve_relevant_chunks(chunked_text=[], query="How are you", top_k=1)

def test_empty_query():
    with pytest.raises(ValueError, match="Empty Query"):
        retrieve_relevant_chunks(chunked_text=[
            {"page_number":1,"text":"ABC"},
            {"page_number":2, "text":"CDE"},
            {"page_number":3, "text":"EFG"}], 
            query=" ", 
            top_k=1)

def test_invalid_top_k():
    with pytest.raises(ValueError, match="top_k must be greater than zero"):
        retrieve_relevant_chunks(chunked_text=[
                    {"page_number":1,"text":"ABC"},
                    {"page_number":2, "text":"CDE"},
                    {"page_number":3, "text":"EFG"}], 
                    query="ABC", 
                    top_k=0)

def test_no_relevant_chunks():
    chunked_text = [{"page_number":1, "text":"Bananas contain potassium."}, {"page_number":2, "text":"Apples contain fiber."}]
    revelant_chunks = retrieve_relevant_chunks(chunked_text=chunked_text, query="How do airplanes fly?", top_k=2)

    assert revelant_chunks == []

def test_invalid_min_similarity():
    with pytest.raises(ValueError, match="min_similarity must be between 0 and 1"):
        retrieve_relevant_chunks(chunked_text=[
                    {"page_number":1,"text":"ABC"},
                    {"page_number":2, "text":"CDE"},
                    {"page_number":3, "text":"EFG"}], 
                    query="ABC", 
                    top_k=1,
                    min_similarity=1.1)

def test_negative_min_similarity():
    with pytest.raises(ValueError, match="min_similarity must be between 0 and 1"):
        retrieve_relevant_chunks(chunked_text=[
                            {"page_number":1,"text":"ABC"},
                            {"page_number":2, "text":"CDE"},
                            {"page_number":3, "text":"EFG"}], 
                            query="ABC", 
                            top_k=1,
                            min_similarity=-0.1)

def test_valid_min_similarity():
    revelant_chunk = retrieve_relevant_chunks(chunked_text=[
                        {"page_number":1,"text":"ABC"},
                        {"page_number":2, "text":"CDE"},
                        {"page_number":3, "text":"EFG"}], 
                        query="ABC", 
                        top_k=1,
                        min_similarity=0)
    assert isinstance(revelant_chunk, list)

    revelant_chunk = retrieve_relevant_chunks(chunked_text=[
                        {"page_number":1,"text":"ABC"},
                        {"page_number":2, "text":"CDE"},
                        {"page_number":3, "text":"EFG"}], 
                        query="ABC", 
                        top_k=1,
                        min_similarity=1)
    assert isinstance(revelant_chunk, list)

def test_empty_text_chunks():
    with pytest.raises(ValueError, match="Chunks contain no usable text"):
        retrieve_relevant_chunks(chunked_text=[{"page_number":1,"text":" "},{"page_number":2,"text":"  "}], query="ABC", top_k=1)