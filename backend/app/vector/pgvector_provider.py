"""PGVector Provider - PostgreSQL pgvector integration."""
import json

from sqlalchemy import bindparam, cast, column, literal, select, table, text
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.types import UserDefinedType


class _Vector(UserDefinedType):
    cache_ok = True

    def get_col_spec(self, **kw):
        return "VECTOR"


class PGVectorProvider:
    def __init__(self, dimension: int = 384):
        self.dimension = dimension

    async def ensure_extension(self, db: AsyncSession):
        await db.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))

    async def insert_embedding(self, db: AsyncSession, table_name: str, id: str, embedding: list[float], metadata: dict | None = None):
        embedding_str = "[" + ",".join(str(x) for x in embedding) + "]"
        tbl = table(
            table_name,
            column("id"),
            column("metadata"),
            column("embedding"),
        )
        stmt = pg_insert(tbl).values(
            id=id,
            embedding=cast(literal(embedding_str), _Vector()),
            metadata=json.dumps(metadata) if metadata else None,
        )
        stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_={
                "embedding": stmt.excluded.embedding,
                "metadata": stmt.excluded.metadata,
            },
        )
        await db.execute(stmt)
        await db.flush()

    async def search(self, db: AsyncSession, table_name: str, query_embedding: list[float], limit: int = 10) -> list[dict]:
        query_str = "[" + ",".join(str(x) for x in query_embedding) + "]"
        tbl = table(table_name, column("id"), column("metadata"), column("embedding"))
        distance = tbl.c.embedding.op("<=>", is_comparison=True)(cast(bindparam("query"), _Vector()))
        stmt = (
            select(tbl.c.id, tbl.c.metadata, (1 - distance).label("similarity"))
            .order_by(distance.asc())
            .limit(limit)
        )
        result = await db.execute(stmt, {"query": query_str})
        return [{"id": row[0], "metadata": row[1], "similarity": round(float(row[2]), 4)} for row in result.all()]