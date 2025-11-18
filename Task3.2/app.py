from fastapi import FastAPI
import chromadb
from sentence_transformers import SentenceTransformer
import openai
import os
import time

app = FastAPI()

model = SentenceTransformer('all-MiniLM-L6-v2')
client = chromadb.PersistentClient(path='./chroma_db')
collection = client.get_collection('qa_collection')
openai.api_key = os.getenv('OPENAI_API_KEY')

@app.post("/qa")
def qa_endpoint(question: str):
    start = time.time()
    query_emb = model.encode([question])[0]
    results = collection.query(query_embeddings=[query_emb], n_results=5)
    retrieval_time = time.time() - start
    chunks = results['documents'][0]
    # Generate answer with inline citations
    context = '\n\n'.join([f"[{i+1}] {chunk}" for i, chunk in enumerate(chunks)])
    prompt = f"Use the following context to answer the question. Provide inline citations like [1], [2], etc.\n\nContext:\n{context}\n\nQuestion: {question}\n\nAnswer:"
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300
    )
    answer = response.choices[0].message.content.strip()
    return {
        "answer": answer,
        "retrieval_time_ms": retrieval_time * 1000
    }