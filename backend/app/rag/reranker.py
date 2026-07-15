"""Reranker — Cross-encoder reranking for search results."""
from dataclasses import dataclass
from typing import Any


class Reranker:
    def __init__(self):
        self._model = None

    async def rerank(self, query: str, results: list[dict], top_k: int = 5) -> list[dict]:
        for result in results:
            content = result.get("content", "")
            relevance = self._simple_relevance(query, content)
            result["rerank_score"] = relevance

        results.sort(key=lambda x: x.get("rerank_score", 0), reverse=True)
        return results[:top_k]

    def _simple_relevance(self, query: str, content: str) -> float:
        query_words = set(query.lower().split())
        content_words = set(content.lower().split())
        if not query_words:
            return 0.0
        overlap = len(query_words & content_words)
        return overlap / len(query_words)
