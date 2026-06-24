from clients.embed_client import generate_embedding
import math


def cosine_similarity(vec1, vec2):

    dot = sum(a * b for a, b in zip(vec1, vec2))

    norm1 = math.sqrt(sum(a * a for a in vec1))

    norm2 = math.sqrt(sum(b * b for b in vec2))

    return dot / (norm1 * norm2)


def retrieve(query, embedded_chunks, top_k=3):

    query_embedding = generate_embedding(query)

    scores = []

    for chunk in embedded_chunks:

        score = cosine_similarity(
            query_embedding,
            chunk["embedding"]
        )

        scores.append({
            "score": score,
            "chunk": chunk
        })

    scores.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scores[:top_k]
