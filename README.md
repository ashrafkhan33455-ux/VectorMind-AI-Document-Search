# VectorMind — AI-Powered Semantic Document Search

VectorMind is a Python web application that helps users find relevant passages inside PDF documents using natural-language queries. Rather than matching keywords alone, it compares semantic embeddings to retrieve passages that are related to the meaning of a query.

## Features

- Upload a text-based PDF through a Streamlit interface.
- Extract text page by page and split it into overlapping passages.
- Generate document and query embeddings with a pretrained Sentence Transformer.
- Search a FAISS vector index and return up to three ranked passages.
- Display page numbers, similarity scores and original passage text.

## Technology stack

| Component | Technology |
| --- | --- |
| User interface | Streamlit |
| PDF parsing | PyPDF |
| Embedding model | Sentence Transformers, all-MiniLM-L6-v2 |
| Vector search | FAISS (CPU), IndexFlatIP |
| Numerical arrays | NumPy |
| Programming language | Python |

## How it works

```mermaid
flowchart TD
    A[Upload PDF] --> B[Extract text per page]
    B --> C[Split into overlapping passages]
    C --> D[Create normalized embeddings]
    D --> E[Build FAISS inner-product index]
    F[Natural-language query] --> G[Encode query]
    G --> H[Rank passages by similarity]
    E --> H
    H --> I[Show up to 3 passages with page references]
```

Each page is split into chunks of up to 150 words with a stride of 120 words (up to 30 words of overlap). The pretrained model generates normalized vectors. FAISS ranks the vectors by inner product, equivalent to cosine similarity for normalized vectors. The matching passages are presented with their original text and page numbers.

## Getting started

Create a virtual environment using a Python version compatible with the dependencies, then install the requirements.

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

On macOS or Linux:

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Open the local address printed by Streamlit (typically http://localhost:8501). The first search may download the pretrained embedding model, so internet access and available disk space are required for that initial setup.

### Try the application

1. Upload a text-based PDF that you have permission to use.
2. Type a question or a phrase related to its content.
3. Click **Search**.
4. Review the ranked passages, page numbers and similarity scores.

## Limitations and future improvements

- VectorMind retrieves passages; it does not generate answers with a large language model.
- Scanned PDFs and image-only pages are not supported without OCR.
- The index is rebuilt on each search, which may be inefficient for long documents.
- Similarity scores are rankings, not calibrated probabilities or guarantees of relevance.
- Future work could introduce cached indexes, support multiple files, OCR, robust PDF error handling and retrieval-quality benchmarks.

## Verification

The original application and dependency file are preserved. Python syntax validation passed during preparation. End-to-end testing with the pretrained model and live Streamlit interface has not been performed in this environment.

## Repository files

- `app.py` — original application
- `requirements.txt` — dependency list
- `docs/testing.md` — manual verification checklist
- `.gitignore` — excludes local environments, caches and private uploads
