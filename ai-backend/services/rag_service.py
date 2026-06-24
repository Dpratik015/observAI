from clients.embed_client import generate_embedding
from rag.chroma_store import collection


def search(query):

    embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    return results["documents"][0]
