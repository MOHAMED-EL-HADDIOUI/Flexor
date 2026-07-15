"""Semantic Cache — Cache search results by semantic similarity."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CacheEntry:
    query: str
    query_embedding: list[float] | None
    results: list[dict]
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class SemanticCache:
    def __init__(self, similarity_threshold: float = 0.95, ttl_seconds: int = 3600):
        self._cache: list[CacheEntry] = []
        self.similarity_threshold = similarity_threshold
        self.ttl_seconds = ttl_seconds
        self._hits = 0
        self._misses = 0

    async def get(self, query: str, query_embedding: list[float] | None = None) -> list[dict] | None:
        now = datetime.now(timezone.utc)
        for entry in self._cache:
            if (now - entry.created_at).total_seconds() > self.ttl_seconds:
                continue
            if query_embedding and entry.query_embedding:
                similarity = self._cosine_similarity(query_embedding, entry.query_embedding)
                if similarity >= self.similarity_threshold:
                    self._hits += 1
                    return entry.results
            elif entry.query == query:
                self._hits += 1
                return entry.results

        self._misses += 1
        return None

    async def set(self, query: str, results: list[dict], query_embedding: list[float] | None = None):
        self._cache.append(CacheEntry(query=query, query_embedding=query_embedding, results=results))
        if len(self._cache) > 10000:
            self._cache = self._cache[-5000:]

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
        total = self._hits + self._misses
        return {"entries": len(self._cache), "hits": self._hits, "misses": self._misses, "hit_rate": round(self._hits / max(total, 1) * 100, 1)}
