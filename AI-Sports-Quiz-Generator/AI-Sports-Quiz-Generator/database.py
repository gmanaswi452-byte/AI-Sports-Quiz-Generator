import json
import chromadb
from sentence_transformers import SentenceTransformer
from config import CHROMA_PATH, DATA_FILE

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Initialize ChromaDB client
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection("sports_quiz")


def load_data():
    """Load sports facts into ChromaDB."""
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    for i, item in enumerate(data):
        embedding = model.encode(item["fact"]).tolist()

        collection.add(
            ids=[str(i)],
            documents=[item["fact"]],
            embeddings=[embedding],
            metadatas=[{"sport": item["sport"]}]
        )

    print("Sports facts added to ChromaDB.")


def search_data(query, n_results=3):
    """Search for relevant sports facts."""
    embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=n_results
    )

    return results["documents"][0]