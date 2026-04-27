import numpy as np
from rag_app.models import Document
from rag_app.services.embedding_service import get_embedding
from rag_app.services.gemini_service import generate_answer


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


def run_rag(query):
    # Step 1: get query embedding
    query_embedding = get_embedding(query)

    # Step 2: fetch all documents
    docs = Document.objects.all()

    # Step 3: compute similarity
    scored = []
    for doc in docs:
        if not doc.embedding:
            continue
        sim = cosine_similarity(query_embedding, doc.embedding)
        scored.append((sim, doc))

    # Step 4: get top 3 docs
    scored.sort(reverse=True, key=lambda x: x[0])
    top_docs = [d for _, d in scored[:3]]

    # Step 5: prepare context
    context = "\n".join([d.content for d in top_docs])

    # Step 6: generate answer
    answer = generate_answer(query, context)

    return answer, query_embedding, top_docs