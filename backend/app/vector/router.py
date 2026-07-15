"""Vector Router — Route to appropriate vector provider."""
from app.vector.pgvector_provider import PGVectorProvider


class VectorRouter:
    def __init__(self):
        self._providers = {
            "pgvector": PGVectorProvider(),
        }
        self._default = "pgvector"

    def get_provider(self, provider_name: str | None = None):
        name = provider_name or self._default
        return self._providers.get(name)

    def list_providers(self) -> list[str]:
        return list(self._providers.keys())


vector_router = VectorRouter()
