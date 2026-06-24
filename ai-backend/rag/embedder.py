from clients.embed_client import generate_embedding


def embed_chunks(chunks):

    embedded_chunks = []

    for chunk in chunks:

        embedding = generate_embedding(
            chunk["content"]
        )

        embedded_chunks.append({

            "filename": chunk["filename"],

            "content": chunk["content"],

            "embedding": embedding

        })

    return embedded_chunks
