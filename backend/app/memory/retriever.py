"""Memory Retriever — Vector search and hybrid retrieval."""
from dataclasses import dataclass, field
from typing import Any
import hashlib


@dataclass
class MemoryResult:
    id: str
    content: Any
    score: float
    source: str
    metadata: dict[str, Any] = field(default_factory=dict)


class MemoryRetriever:
    def __init__(self):
        self._embeddings: dict[str, list[float]] = {}
        self._memories: dict[str, dict] = {}

    def store(self, memory_id: str, content: Any, embedding: list[float] | None = None, metadata: dict | None = None):
        self._memories[memory_id] = {"content": content, "metadata": metadata or {}}
        if embedding:
            self._embeddings[memory_id] = embedding
        else:
            self._embeddings[memory_id] = self._simple_embedding(str(content))

    def search(self, query: str, limit: int = 10) -> list[MemoryResult]:
        query_embedding = self._simple_embedding(query)
        scores = []
        for mem_id, emb in self._embeddings.items():
            score = self._cosine_similarity(query_embedding, emb)
            scores.append((mem_id, score))
        scores.sort(key=lambda x: x[1], reverse=True)
        results = []
        for mem_id, score in scores[:limit]:
            mem = self._memories.get(mem_id, {})
            results.append(MemoryResult(
                id=mem_id,
                content=mem.get("content"),
                score=score,
                source="memory",
                metadata=mem.get("metadata", {}),
            ))
        return results

    def _simple_embedding(self, text: str) -> list[float]:
        hash_val = hashlib.md5(text.encode()).hexdigest()
        return [int(hash_val[i:i+2], 16) / 255.0 for i in range(0, min(32, len(hash_val)), 2)]

    def _cosine_similarity(self, a: list[float], b: list[float]) -> float:
        if len(a) != len(b):
            return 0.0
        dot_product = sum(x * y for x, y in zip(a, b))
        norm_a = sum(x * x for x in a) ** 0.5
        norm_b = sum(x * x for x in b) ** 0.5
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot_product / (norm_a * norm_b)

    def get_stats(self) -> dict:
        return {"total_memories": len(self._memories), "total_embeddings": len(self._embeddings)}
