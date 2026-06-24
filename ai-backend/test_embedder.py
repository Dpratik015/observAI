from rag.loader import load_documents
from rag.chunker import chunk_documents
from rag.embedder import embed_chunks

documents = load_documents()

chunks = chunk_documents(documents)

embedded = embed_chunks(chunks)

print(embedded[0]["filename"])

print()

print(embedded[0]["content"])

print()

#print(len(embedded[0]["embedding"]))
print(embedded[0]["embedding"])

#print(embedded[1]["filename"])
#
#print()
#
#print(embedded[1]["content"])
#
#print()
#
#print(len(embedded[1]["embedding"]))
#
#print(embedded[2]["filename"])
#
#print()
#
#print(embedded[2]["content"])
#
#print()
#
#print(len(embedded[2]["embedding"]))