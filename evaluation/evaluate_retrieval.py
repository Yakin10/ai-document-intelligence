import json
from pathlib import Path
from docintel.retrieval import retrieve_relevant_chunks

def load_dataset() -> json:
    path = Path(__file__).with_name("retrieval_dataset.json")
    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return data

def evaluate_retrieval(dataset: list[dict], top_k: int=2) -> dict:
    if not dataset:
        raise ValueError("Dataset Empty")
    avg_precision = 0
    avg_recall = 0
    avg_reciprocal_rank = 0
    for data in dataset:
        query = data["query"]
        chunks = data["chunks"]
        relevant_ids = data["relevant_chunk_ids"]
        if not relevant_ids:
            raise ValueError("Relevant chunk IDs cannot be empty.")
        retrieved_chunks=retrieve_relevant_chunks(
            chunked_text = chunks,
            query = query,
            top_k = top_k
        )
        retrieved_ids = [chunk["id"] for chunk in retrieved_chunks]
        matches = set(relevant_ids)&set(retrieved_ids)
        precision = len(matches) / top_k
        recall = len(matches)/len(relevant_ids)
        reciprocal_rank = 0
        for pos, chunk_id in enumerate(retrieved_ids):
            if chunk_id in relevant_ids:
                reciprocal_rank = 1/(pos+1)
                break
        avg_precision += precision
        avg_recall += recall
        avg_reciprocal_rank += reciprocal_rank
    avg_precision /= len(dataset)
    avg_reciprocal_rank /= len(dataset)
    avg_recall /= len(dataset)

    return {
        "precision_at_k":avg_precision,
        "recall_at_k":avg_recall,
        "mrr" : avg_reciprocal_rank
    }

if __name__ == "__main__":
    data = load_dataset()
    result = evaluate_retrieval(dataset=data, top_k=2)
    print(result)