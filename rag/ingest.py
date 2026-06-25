import pandas as pd
import faiss
import pickle

from services.embedding_service import get_embeddings

df = pd.read_csv("data/netflix_titles.csv")
df.fillna("", inplace=True)

documents = []
metadata = []

for _, row in df.iterrows():

    text = f"""
    Title: {row['title']}
    Genre: {row['genres']}
    Description: {row['description']}
    """

    documents.append(text)

    metadata.append({
        "title": row["title"],
        "genre": row["genres"],
        "description": row["description"]
    })

embeddings = get_embeddings(documents)

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, "vector_store/index.faiss")

with open("vector_store/meta.pkl", "wb") as f:
    pickle.dump(metadata, f)

print("✅ Vector DB Created Successfully")