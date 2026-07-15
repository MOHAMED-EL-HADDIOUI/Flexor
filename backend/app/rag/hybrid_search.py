"""Hybrid Search Engine — Combine vector and keyword search."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class SearchResult:
    id: str
    content: str
    score: float
    source: str
    metadata: dict = field(default_factory=dict)


class HybridSearchEngine:
    def __init__(self, vector_weight: float = 0.7, keyword_weight: float = 0.3):
        self.vector_weight = vector_weight
        self.keyword_weight = keyword_weight
        self._index: list[dict] = []

    async def index_document(self, doc_id: str, content: str, embedding: list[float] | None = None, metadata: dict | None = None):
        self._index.append({
            "id": doc_id,
            "content": content,
            "embedding": embedding,
            "metadata": metadata or {},
            "indexed_at": datetime.now(timezone.utc).isoformat(),
        })

    async def search(self, query: str, query_embedding: list[float] | None = None, limit: int = 10, filters: dict | None = None) -> list[dict]:
        results = []
        for doc in self._index:
            if filters:
                skip = False
                for key, value in filters.items():
                    if doc.get("metadata", {}).get(key) != value:
                        skip = True
                        break
                if skip:
                    continue

            keyword_score = self._keyword_similarity(query, doc["content"])
            vector_score = 0.0
            if query_embedding and doc.get("embedding"):
                vector_score = self._cosine_similarity(query_embedding, doc["embedding"])

            final_score = vector_score * self.vector_weight + keyword_score * self.keyword_weight

            results.append({
                "id": doc["id"],
                "content": doc["content"],
                "score": round(final_score, 4),
                "metadata": doc.get("metadata", {}),
            })

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    def _keyword_similarity(self, query: str, content: str) -> float:
        query_words = set(query.lower().split())
        content_words = set(content.lower().split())
        if not query_words:
            return 0.0
        overlap = len(query_words & content_words)
        return overlap / len(query_words)

    def _cosine_similarity(self, a: list[float], b: list[float]) -> float:
        if len(a) != len(b):
            return 0.0
        dot = sum(x * y for x, y in zip(a, b))
        norm_a = sum(x * x for x in a) ** 0.5
        norm_b = sum(x * x for x in b) ** 0.5
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

    def get_stats(self) -> dict:
        return {"total_documents": len(self._index)}


from datetime import datetime
