"""Unified Search — Search across notes, documents, tasks, meetings, projects, knowledge."""
from dataclasses import dataclass
from typing import Any


class UnifiedSearch:
    def __init__(self):
        self._index: dict[str, list[dict]] = {
            "notes": [], "documents": [], "tasks": [], "meetings": [], "projects": [], "knowledge": [],
        }

    async def index_item(self, item_type: str, item_id: str, title: str, content: str, metadata: dict | None = None):
        if item_type in self._index:
            self._index[item_type].append({
                "id": item_id, "title": title, "content": content,
                "metadata": metadata or {}, "text": f"{title} {content}",
            })

    async def search(self, query: str, item_types: list[str] | None = None, limit: int = 20) -> list[dict]:
        query_words = set(query.lower().split())
        results = []

        types_to_search = item_types or list(self._index.keys())
        for item_type in types_to_search:
            for item in self._index.get(item_type, []):
                doc_words = set(item["text"].lower().split())
                overlap = len(query_words & doc_words)
                score = overlap / max(len(query_words), 1)
                if score > 0:
                    results.append({
                        "id": item["id"], "type": item_type, "title": item["title"],
                        "score": round(score, 4), "metadata": item.get("metadata", {}),
                    })

        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    def get_stats(self) -> dict:
        return {k: len(v) for k, v in self._index.items()}
