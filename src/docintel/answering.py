
def generate_answer(relevant_chunks: list[dict], query: str) -> dict:
    if not relevant_chunks:
        return {"answer":"I couldn't find relevant information in the document to answer this question.","sources":[]}
    if not any(chunk["text"].strip() for chunk in relevant_chunks):
        return {"answer":"I couldn't find relevant information in the document to answer this question.","sources":[]}

    response = "\n\n".join(chunk["text"] for chunk in relevant_chunks)
    sources = list(dict.fromkeys(chunk["page_number"] for chunk in relevant_chunks))
    return {"answer":response, "sources":sources}