# AI Document Intelligence

A PDF question-answering application that uses Natural Language Processing (NLP) and information retrieval techniques to find relevant information from uploaded documents and return answers with source-page references.

## Overview

AI Document Intelligence is an end-to-end machine learning application designed to make information retrieval from PDF documents easier.

Users can upload a PDF document and ask questions about its contents. The application extracts text while preserving page information, splits the extracted content into overlapping chunks, and uses TF-IDF vectorization with cosine similarity to retrieve the most relevant passages.

The application returns the retrieved text along with source-page references. When no relevant information is found, it returns an insufficient-evidence response instead of presenting unrelated content as an answer.

## Features

- **PDF Text Extraction:** Extracts text from PDF documents while preserving page numbers.
- **Text Chunking:** Splits document content into smaller, overlapping chunks.
- **Information Retrieval:** Uses TF-IDF vectorization and cosine similarity to rank relevant text chunks.
- **Question Answering:** Returns relevant extracted passages in response to user questions.
- **Source References:** Identifies the PDF pages containing retrieved information.
- **Insufficient-Evidence Handling:** Returns a fallback response when no relevant content is retrieved.
- **REST API:** Exposes document question-answering functionality through FastAPI.
- **Retrieval Evaluation:** Evaluates retrieval performance using Precision@K, Recall@K, and Mean Reciprocal Rank (MRR).
- **Automated Testing:** Includes tests for core application functionality and API behavior.
- **Docker Support:** Packages the application into a container for consistent execution.

## Architecture

The application follows this processing pipeline:

```text
PDF Upload
    |
    v
PDF Text Extraction
    |
    v
Page-Aware Text Chunking
    |
    v
TF-IDF Vectorization
    |
    v
Cosine Similarity Retrieval
    |
    v
Relevant Text Chunks
    |
    v
Answer Generation
    |
    v
Answer + Source Page References
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Machine Learning / NLP | Scikit-learn, TF-IDF |
| Similarity Measurement | Cosine Similarity |
| Data Processing | NumPy |
| PDF Processing | pypdf |
| API Development | FastAPI |
| Testing | Pytest |
| Containerization | Docker |
| Version Control | Git, GitHub |

## Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ai-document-intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
pip install -e .
```

## Usage

### Run the API locally

```bash
uvicorn docintel.api:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Ask questions about a PDF

1. Open the interactive API documentation at `/docs`.
2. Expand the `POST /ask` endpoint.
3. Upload a PDF document.
4. Enter your question.
5. Execute the request.

The API returns a JSON response containing:

- The submitted question.
- The retrieved answer text.
- Source page numbers.

## Evaluation

The retrieval component is evaluated using a custom dataset containing 15 question-and-relevant-chunk examples.

The following information retrieval metrics are implemented:

| Metric | Description |
|---|---|
| Precision@K | Proportion of the top K retrieved chunks that are relevant. |
| Recall@K | Proportion of relevant chunks retrieved within the top K results. |
| Mean Reciprocal Rank (MRR) | Measures the ranking position of the first relevant retrieved chunk. |

### Current Evaluation Results

| Metric | Score |
|---|---:|
| Precision@2 | 43.33% |
| Recall@2 | 86.67% |
| MRR | 0.80 |

**Note:** These results are based on a small synthetic evaluation dataset using three distinct text chunks. They should not be interpreted as representative real-world performance.

To run the evaluation:

```bash
python evaluation/evaluate_retrieval.py
```

## Testing

The project includes automated tests covering:

- PDF ingestion and validation.
- Text chunking and overlap.
- Retrieval and ranking.
- Answer generation.
- End-to-end processing.
- API behavior.
- Retrieval evaluation.

Run the complete test suite:

```bash
python -m pytest -v
```

## Docker

### Build the Docker image

```bash
docker build -t ai-document-intelligence .
```

### Run the container

```bash
docker run -d --name docintel-api -p 8000:8000 ai-document-intelligence
```

Access the API documentation:

```text
http://localhost:8000/docs
```

Stop the container:

```bash
docker stop docintel-api
```

## Limitations

- Retrieval currently uses TF-IDF and lexical similarity rather than semantic embeddings.
- Answer generation is extractive: it returns retrieved document passages rather than generating a synthesized response using a Large Language Model (LLM).
- Retrieval evaluation uses a small synthetic dataset and requires broader testing on diverse documents.
- PDF extraction quality depends on the document structure; scanned image-based PDFs may require OCR.

## Future Improvements

- Integrate semantic search using sentence embeddings.
- Explore vector databases for scalable document retrieval.
- Add LLM-based answer synthesis with evidence-grounded responses.
- Improve retrieval evaluation using larger and more diverse datasets.
- Add OCR support for scanned PDF documents.
- Introduce user interface functionality for document uploads and question answering.
- Deploy the application to a cloud platform.

---

**Project Focus:** End-to-end machine learning, NLP, information retrieval, API development, testing, and containerization.