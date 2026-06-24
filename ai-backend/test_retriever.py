from rag.loader import load_documents
from rag.chunker import chunk_documents
from rag.embedder import embed_chunks
from rag.retriever import retrieve

documents = load_documents()

chunks = chunk_documents(documents)

embedded_chunks = embed_chunks(chunks)

results = retrieve(
    "How do I recover Loki storage?",
    embedded_chunks
)

for result in results:

    print("=" * 50)

    print("Similarity Score:")

    print(result["score"])

    print()

    print(result["chunk"]["filename"])

    print()

    print(result["chunk"]["content"])