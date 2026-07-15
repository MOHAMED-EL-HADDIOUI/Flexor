"""Vector Platform — Document ingestion, chunking, embedding, retrieval."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class VectorDocument:
    id: str
    content: str
    chunk: str
    embedding: list[float] | None = None
    metadata: dict = field(default_factory=dict)


class VectorPlatform:
    def __init__(self):
        self._documents: list[VectorDocument] = []
        self._index_stats: dict[str, int] = {"total_documents": 0, "total_chunks": 0}

    async def ingest_document(self, content: str, chunk_size: int = 512, metadata: dict | None = None) -> dict:
        chunks = [content[i:i+chunk_size] for i in range(0, len(content), chunk_size)]
        for chunk in chunks:
            self._counter = getattr(self, '_counter', 0) + 1
            doc = VectorDocument(id=f"doc_{self._counter}", content=content[:200], chunk=chunk, metadata=metadata or {})
            self._documents.append(doc)

        self._index_stats["total_documents"] += 1
        self._index_stats["total_chunks"] += len(chunks)
        return {"chunks_created": len(chunks), "total_documents": self._index_stats["total_documents"]}

    async def search(self, query: str, limit: int = 10) -> list[dict]:
        query_words = set(query.lower().split())
        results = []
        for doc in self._documents:
            chunk_words = set(doc.chunk.lower().split())
            overlap = len(query_words & chunk_words)
            score = overlap / max(len(query_words), 1)
            if score > 0:
                results.append({"id": doc.id, "chunk": doc.chunk[:100], "score": round(score, 4), "metadata": doc.metadata})
        results.sort(key=lambda x: x["score"], reverse=True)
        return results[:limit]

    def get_index_stats(self) -> dict:
        return self._index_stats
