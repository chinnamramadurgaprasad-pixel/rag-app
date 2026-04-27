from rest_framework.decorators import api_view
from rest_framework.response import Response
import time

from .services.cache_service import get_kv_cache, get_semantic_cache, set_kv_cache, set_semantic_cache
from .services.rag_pipeline import run_rag
from .services.embedding_service import get_embedding
from .models import QueryLog


@api_view(['POST'])
def ask_question(request):
    try:
        query = request.data.get("question")

        if not query:
            return Response({"error": "No question provided"}, status=400)

        answer, embedding, docs = run_rag(query)

        return Response({
            "answer": answer,
            "documents": [d.content for d in docs]
        })

    except Exception as e:
        print("ERROR:", str(e))  # 👈 VERY IMPORTANT
        return Response({"error": str(e)}, status=500)

@api_view(['GET'])
def metrics(request):
    logs = QueryLog.objects.all()

    total = logs.count()
    hits = logs.filter(cache_hit=True).count()

    avg = (
        sum(l.response_time_ms for l in logs) / total
        if total > 0 else 0
    )

    return Response({
        "total_queries": total,
        "cache_hits": hits,
        "hit_rate": round(hits / total, 2) if total > 0 else 0,
        "avg_response_time_ms": round(avg, 2)
    })