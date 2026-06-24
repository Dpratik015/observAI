from rag.loader import load_documents
from rag.chunker import chunk_documents

documents = load_documents()

chunks = chunk_documents(documents)

for chunk in chunks:

    print("=" * 50)

    print(chunk["filename"])

    print()

    print(chunk["content"])