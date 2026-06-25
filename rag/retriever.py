import faiss
import pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

index = faiss.read_index("vector_store/index.faiss")

with open("vector_store/meta.pkl", "rb") as f:
    metadata = pickle.load(f)

def retrieve(query, k=5):

    query_vec = model.encode([query])

    _, indices = index.search(query_vec, k)

    results = []

    for i in indices[0]:
        results.append(metadata[i])

    return results