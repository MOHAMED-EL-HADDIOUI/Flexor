"""Intelligence Router — Route knowledge, agent, and expertise requests."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class IntelligenceRequest:
    id: str
    request_type: str  # knowledge, agent, expertise
    query: str
    source: str
    result: dict = field(default_factory=dict)
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class IntelligenceRouter:
    def __init__(self):
        self._requests: list[IntelligenceRequest] = []
        self._routes: dict[str, str] = {}
        self._counter = 0

    async def route_request(self, request_type: str, query: str, source: str) -> dict:
        self._counter += 1
        request = IntelligenceRequest(
            id=f"req_{self._counter}",
            request_type=request_type,
            query=query,
            source=source,
        )
        self._requests.append(request)

        route = self._routes.get(request_type, "default")
        return {
            "request_id": request.id,
            "type": request_type,
            "route": route,
            "status": "routed",
        }

    def register_route(self, request_type: str, route: str):
        self._routes[request_type] = route

    def get_requests(self, limit: int = 20) -> list[dict]:
        return [{"id": r.id, "type": r.request_type, "query": r.query, "source": r.source} for r in self._requests[-limit:]]

    def get_stats(self) -> dict:
        types = {}
        for r in self._requests:
            types[r.request_type] = types.get(r.request_type, 0) + 1
        return {"total_requests": len(self._requests), "by_type": types}
