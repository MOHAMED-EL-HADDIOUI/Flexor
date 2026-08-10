"""Hybrid Search — Combine vector search with keyword search."""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text


def _quote_identifier(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


class HybridSearch:
    def __init__(self):
        self._weights = {"vector": 0.7, "keyword": 0.3}

    async def search(self, db: AsyncSession, query: str, query_embedding: list[float], table: str, limit: int = 10) -> list[dict]:
        embedding_str = "[" + ",".join(str(x) for x in query_embedding) + "]"

        quoted_table = _quote_identifier(table)
        sql = (
            "SELECT id, metadata, 1 - (embedding <=> :query::vector) AS similarity "
            "FROM " + quoted_table + " "
            "ORDER BY embedding <=> :query::vector LIMIT :limit"
        )
        vector_results = await db.execute(
            text(sql),
            {"query": embedding_str, "limit": limit * 2},
        )
        vector_rows = {row[0]: {"id": row[0], "metadata": row[1], "vector_score": float(row[2])} for row in vector_results.all()}

        for doc_id, doc in vector_rows.items():
            doc["final_score"] = doc["vector_score"] * self._weights["vector"]

        results = sorted(vector_rows.values(), key=lambda x: x["final_score"], reverse=True)[:limit]
        return results