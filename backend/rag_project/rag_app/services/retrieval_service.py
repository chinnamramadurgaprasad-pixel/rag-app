import numpy as np
from rag_app.models import Document


def cosine_sim(a, b):
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def retrieve_docs(query_embedding):
    docs = Document.objects.all()

    scored = []
    for d in docs:
        if not d.embedding:
            continue
        sim = cosine_sim(query_embedding, d.embedding)
        scored.append((sim, d))

    scored.sort(reverse=True, key=lambda x: x[0])

    return [d for _, d in scored[:3]]