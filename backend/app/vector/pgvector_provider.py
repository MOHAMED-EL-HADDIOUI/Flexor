"""PGVector Provider — PostgreSQL pgvector integration."""
import numpy as np
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text


class PGVectorProvider:
    def __init__(self, dimension: int = 384):
        self.dimension = dimension

    async def ensure_extension(self, db: AsyncSession):
        await db.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))

    async def insert_embedding(self, db: AsyncSession, table: str, id: str, embedding: list[float], metadata: dict | None = None):
        embedding_str = "[" + ",".join(str(x) for x in embedding) + "]"
        await db.execute(
            text(f"INSERT INTO {table} (id, embedding, metadata) VALUES (:id, :embedding::vector, :metadata) ON CONFLICT (id) DO UPDATE SET embedding = :embedding::vector, metadata = :metadata"),
            {"id": id, "embedding": embedding_str, "metadata": json.dumps(metadata) if metadata else None},
        )
        await db.flush()

    async def search(self, db: AsyncSession, table: str, query_embedding: list[float], limit: int = 10) -> list[dict]:
        query_str = "[" + ",".join(str(x) for x in query_embedding) + "]"
        result = await db.execute(
            text(f"SELECT id, metadata, 1 - (embedding <=> :query::vector) AS similarity FROM {table} ORDER BY embedding <=> :query::vector LIMIT :limit"),
            {"query": query_str, "limit": limit},
        )
        return [{"id": row[0], "metadata": row[1], "similarity": round(float(row[2]), 4)} for row in result.all()]


import json
