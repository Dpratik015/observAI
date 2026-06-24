from rag.loader import load_documents
from rag.chunker import chunk_documents
from rag.embedder import embed_chunks

from rag.chroma_store import collection

documents = load_documents()

chunks = chunk_documents(documents)

embedded_chunks = embed_chunks(chunks)

for index, chunk in enumerate(embedded_chunks):

    collection.add(

        ids=[str(index)],

        embeddings=[chunk["embedding"]],

        documents=[chunk["content"]],

        metadatas=[
            {
                "filename": chunk["filename"]
            }
        ]

    )

print("Stored Successfully")