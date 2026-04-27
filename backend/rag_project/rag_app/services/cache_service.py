import redis
import hashlib
import json
import numpy as np
from rag_app.models import QueryCache

# Redis connection (safe)
r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

CACHE_EXPIRY = 3600  # 1 hour
SIMILARITY_THRESHOLD = 0.95

def get_kv_cache(query):
    try:
        key = f"answer:{hashlib.md5(query.encode()).hexdigest()}"
        data = r.get(key)
        return json.loads(data) if data else None
    except Exception as e:
        print(f"KV Cache Get Error: {e}")
        return None


def set_kv_cache(query, answer):
    try:
        key = f"answer:{hashlib.md5(query.encode()).hexdigest()}"
        r.set(key, json.dumps(answer), ex=CACHE_EXPIRY)
    except Exception as e:
        print(f"KV Cache Set Error: {e}")

def cosine_sim(a, b):
    try:
        a = np.array(a, dtype=float)
        b = np.array(b, dtype=float)

        if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
            return 0.0

        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    except Exception as e:
        print(f"Cosine Error: {e}")
        return 0.0

def get_semantic_cache(query_embedding):
    try:
        if not query_embedding:
            return None

        for item in QueryCache.objects.all():
            if not item.embedding:
                continue

            sim = cosine_sim(query_embedding, item.embedding)

            if sim >= SIMILARITY_THRESHOLD:
                return item.answer
        return None
    except Exception as e:
        print(f"Semantic Cache Error: {e}")
        return None

def set_semantic_cache(query, embedding, answer):
    try:
        if not embedding:
            return

        QueryCache.objects.create(
            query=query,
            embedding=embedding,  # stored as JSON
            answer=answer
        )
    except Exception as e:
        print(f"Semantic Cache Save Error: {e}")