from clients.embed_client import generate_embedding
from rag.chroma_store import collection

query = "How do I recover Loki storage?"

embedding = generate_embedding(query)

results = collection.query(

    query_embeddings=[embedding],

    n_results=3

)

print(results["documents"])