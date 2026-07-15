"""Semantic Search — AI-powered knowledge search."""
from dataclasses import dataclass
from typing import Any


class SemanticSearch:
    def __init__(self):
        self._index: list[dict] = []

    async def index_note(self, note_id: str, title: str, content: str, tags: list[str]):
        self._index.append({
            "id": note_id,
            "title": title,
            "content": content,
            "tags": tags,
            "text": f"{title} {content} {' '.join(tags)}",
        })

    async def search(self, query: str, limit: int = 10) -> list[dict]:
        query_lower = query.lower()
        query_words = set(query_lower.split())

        results = []
        for doc in self._index:
            doc_words = set(doc["text"].lower().split())
            overlap = len(query_words & doc_words)
            score = overlap / max(len(query_words), 1)
            if score > 0:
                results.append({"id": doc["id"], "title": doc["title"], "score": round(score, 4)})

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    def get_index_stats(self) -> dict:
        return {"total_notes": len(self._index)}
