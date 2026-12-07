def split_text_into_chunks(pages: list[dict], chunk_size: int, overlap: int) -> list[dict]:
    if chunk_size <= 0:
        raise ValueError("Chunk Size must be greater than zero.")
    if overlap < 0:
        raise ValueError("Overlap cannot be negative.")
    if overlap >= chunk_size:
        raise ValueError("Overlap must be less than Chunk Size")
    step_size = chunk_size-overlap
    text_chunks = []
    for page in pages:
        page_number = page["page_number"]
        page_text = page["text"].strip()
        pos = 0
        while pos<(len(page_text)):
            text_chunks.append({
                "page_number":page_number,
                "text":page_text[pos:chunk_size+pos]})
            if pos+chunk_size >= len(page_text):
                break
            pos += step_size
    return text_chunks