from docintel.answering import generate_answer

def test_generate_answers_without_chunks():
    response = generate_answer(relevant_chunks=[], query="ABC")
    assert response == {"answer":"I couldn't find relevant information in the document to answer this question.", "sources":[]}

def test_generate_answers_with_chunks():
    response = generate_answer(relevant_chunks=[{"text":"A", "page_number":1},
                                                {"text":"B", "page_number":2},
                                                {"text":"C", "page_number":3}], 
                                                query="ABC")
    assert response == {"answer":"A\n\nB\n\nC", "sources":[1,2,3]}

def test_generate_answer_with_whitespace_chunks():
    response = generate_answer(relevant_chunks=[{"text":" ", "page_number":1}, {"text":"", "page_number":2}], query="ABC")
    assert response == {"answer":"I couldn't find relevant information in the document to answer this question.", "sources":[]}