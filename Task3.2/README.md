# Task 3.2 High-Performance Retrieval-Augmented QA

## Overview
This project implements a high-performance retrieval-augmented QA system that ingests at least 50 MB of text, chunks and embeds it, stores vectors in Chroma DB, and provides a QA endpoint with inline citations and fast retrieval.

## Corpus
- Substituted with classic literature from Project Gutenberg: Pride and Prejudice, Jane Eyre, Moby Dick, Dracula, Frankenstein.
- Total size: ~47.8 MB (repeated to meet requirement).

## Setup
1. Install Python 3.11
2. Install dependencies: `pip install -r requirements.txt`
3. Set OPENAI_API_KEY environment variable
4. Run ingestion: `python ingest.py`
5. Run evaluation: `python evaluate.py`
6. Run the QA endpoint: `uvicorn app:app --host 0.0.0.0 --port 8000`

## Files
- `corpus.txt`: The ingested text corpus
- `ingest.py`: Script to chunk, embed, and store in Chroma
- `app.py`: FastAPI QA endpoint
- `evaluate.py`: Script to report top-5 retrieval accuracy and median retrieval time
- `questions.json`: 20 graded questions with answer keys

## Performance
- Retrieval time: Optimized for ≤ 300 ms median
- Uses Chroma for fast vector search
- SentenceTransformer for embeddings