from rag.loader import load_documents
from rag.chunker import chunk_documents
from rag.embedder import embed_chunks
from rag.retriever import retrieve

documents = load_documents()

chunks = chunk_documents(documents)

embedded_chunks = embed_chunks(chunks)


def search(query):

    results = retrieve(
        query,
        embedded_chunks
    )

    context = ""

    for result in results:

        context += result["chunk"]["content"]
        context += "\n\n"

    return context
