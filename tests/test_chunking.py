from docintel.chunking import split_text_into_chunks
import pytest


def test_chunking():
    chunked_text = split_text_into_chunks(pages=[{"text":"ABCDEFGHIJ","page_number":1}], chunk_size=4, overlap=1)

    assert [{"text":"ABCD", "page_number":1}, {"text":"DEFG", "page_number":1}, {"text":"GHIJ", "page_number":1}] == chunked_text

def test_non_exact_length():
    chunked_text = split_text_into_chunks(pages=[{"text":"ABCDEFGHIJK","page_number":1}], chunk_size=4, overlap=1)

    assert [{"text":"ABCD", "page_number":1}, 
            {"text":"DEFG", "page_number":1}, 
            {"text":"GHIJ", "page_number":1}, 
            {"text":"JK", "page_number":1}] == chunked_text

def test_zero_chunk_size():
    with pytest.raises(ValueError, match="Chunk Size must be greater than zero."):
        split_text_into_chunks(pages=[{"text":"ABCDEFGHIJ","page_number":1}], chunk_size=0, overlap=0)

def test_negative_overlap():
    with pytest.raises(ValueError, match="Overlap cannot be negative."):
        split_text_into_chunks(pages=[{"text":"ABCDEFGHIJKL","page_number":1}], chunk_size=5, overlap=-1)

def test_overlap_equal_to_chunk_size():
    with pytest.raises(ValueError, match="Overlap must be less than Chunk Size"):
        split_text_into_chunks(pages=[{"text":"ABCDEFGHIJK","page_number":1}], chunk_size=4, overlap=4)

def test_empty_text():
    chunked_text = split_text_into_chunks(pages=[{"text":"", "page_number":1}], chunk_size=4, overlap=1)
    assert [] == chunked_text
