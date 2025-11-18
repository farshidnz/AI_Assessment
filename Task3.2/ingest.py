import os
from langchain.text_splitter import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
import numpy as np

def load_corpus(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def chunk_text(text, chunk_size=1000, overlap=200):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
    return splitter.split_text(text)

def embed_chunks(chunks, model_name='all-MiniLM-L6-v2'):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(chunks, show_progress_bar=True)
    return embeddings

def store_in_chroma(chunks, embeddings, collection_name='qa_collection'):
    client = chromadb.PersistentClient(path='./chroma_db')
    collection = client.get_or_create_collection(name=collection_name)
    ids = [str(i) for i in range(len(chunks))]
    collection.add(
        embeddings=embeddings.tolist(),
        documents=chunks,
        ids=ids
    )

if __name__ == "__main__":
    corpus = load_corpus('corpus.txt')
    print(f"Corpus loaded, length: {len(corpus)}")
    chunks = chunk_text(corpus)
    print(f"Number of chunks: {len(chunks)}")
    embeddings = embed_chunks(chunks)
    print(f"Embeddings shape: {embeddings.shape}")
    store_in_chroma(chunks, embeddings)
    print("Ingestion complete")