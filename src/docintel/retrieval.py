from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def retrieve_relevant_chunks(chunked_text: list[dict], query: str, top_k: int, min_similarity: float = 0.1) -> list[dict]:
    if not chunked_text:
        raise ValueError("No chunk Provided")
    if not any(chunk["text"].strip() for chunk in chunked_text):
        raise ValueError("Chunks contain no usable text")
    if not query.strip():
        raise ValueError("Empty Query")
    if top_k < 1:
        raise ValueError("top_k must be greater than zero")
    if not (0 <= min_similarity <= 1):
        raise ValueError("min_similarity must be between 0 and 1")

    tfidf = TfidfVectorizer()
    text = [chunk["text"] for chunk in chunked_text]
    chunk_matrix = tfidf.fit_transform(text)
    query_matrix = tfidf.transform([query])
    cos_sim = cosine_similarity(query_matrix, chunk_matrix)
    sorted_indices = np.argsort(-cos_sim[0])
    filtered_indices = [x for x in sorted_indices if cos_sim[0][x]>=min_similarity]
    top_chunks = filtered_indices[:top_k]

    return [chunked_text[inds] for inds in top_chunks]