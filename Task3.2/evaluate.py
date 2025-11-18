import json
import chromadb
from sentence_transformers import SentenceTransformer
import time
import statistics

def load_questions(path):
    with open(path) as f:
        return json.load(f)

def evaluate(questions, collection, model):
    times = []
    accuracies = []
    for q in questions:
        start = time.time()
        query_emb = model.encode([q['question']])[0]
        results = collection.query(query_embeddings=[query_emb], n_results=5)
        retrieval_time = time.time() - start
        times.append(retrieval_time * 1000)
        retrieved_ids = set(results['ids'][0])
        relevant_ids = set(str(id) for id in q['relevant_chunks'])
        accuracy = 1 if relevant_ids & retrieved_ids else 0
        accuracies.append(accuracy)
    median_time = statistics.median(times)
    top5_accuracy = sum(accuracies) / len(accuracies)
    return median_time, top5_accuracy

if __name__ == "__main__":
    questions = load_questions('questions.json')
    model = SentenceTransformer('all-MiniLM-L6-v2')
    client = chromadb.PersistentClient(path='./chroma_db')
    collection = client.get_collection('qa_collection')
    median_time, accuracy = evaluate(questions, collection, model)
    print(f"Median retrieval time: {median_time:.2f} ms")
    print(f"Top-5 retrieval accuracy: {accuracy:.2f}")

    metrics_file = '/data/metrics.json'
    try:
        with open(metrics_file, 'r') as f:
            metrics_list = json.load(f)
    except FileNotFoundError:
        metrics_list = []
    metrics_list.append({
        'task': '3.2',
        'timestamp': time.time(),
        'median_retrieval_time_ms': median_time,
        'top5_accuracy': accuracy
    })
    with open(metrics_file, 'w') as f:
        json.dump(metrics_list, f, indent=2)