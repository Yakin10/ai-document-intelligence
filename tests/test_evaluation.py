import pytest
from evaluation.evaluate_retrieval import evaluate_retrieval

def test_empty_dataset():
    with pytest.raises(ValueError, match="Dataset Empty"):
        evaluate_retrieval(dataset=[], top_k=1)

def test_empty_relevant_id():
    with pytest.raises(ValueError, match="Relevant chunk IDs cannot be empty."):
        evaluate_retrieval(
            dataset=[{
                "query": "What is machine learning?",
                "chunks": [],
                "relevant_chunk_ids": []
                }],
                top_k=1
        )

def test_evaluation_metrics():
    dataset = [
        {
            "query": "machine learning",
            "chunks": [
                {"id": "chunk_1", "text": "Machine learning models learn from data."},
                {"id": "chunk_2", "text": "FastAPI creates web APIs."}
            ],
            "relevant_chunk_ids": ["chunk_1"]
        }
        ]
    result = evaluate_retrieval(dataset=dataset, top_k=2)
    assert result == {
        "precision_at_k":0.5,
        "recall_at_k":1.0,
        "mrr" : 1.0
    }