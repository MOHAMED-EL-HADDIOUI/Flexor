"""Legacy Intelligence System — Historical knowledge, previous decisions, evolution history, institutional memory."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class LegacyEntry:
    id: str
    entry_type: str  # knowledge, decision, evolution, memory
    content: dict
    era: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class LegacyIntelligenceSystem:
    def __init__(self):
        self._entries: list[LegacyEntry] = []
        self._counter = 0

    async def store_legacy(self, entry_type: str, content: dict, era: str = "current") -> dict:
        self._counter += 1
        entry = LegacyEntry(id=f"leg_{self._counter}", entry_type=entry_type, content=content, era=era)
        self._entries.append(entry)
        return {"entry_id": entry.id, "type": entry_type, "era": era}

    async def retrieve_legacy(self, entry_type: str | None = None, era: str | None = None) -> list[dict]:
        entries = self._entries
        if entry_type:
            entries = [e for e in entries if e.entry_type == entry_type]
        if era:
            entries = [e for e in entries if e.era == era]
        return [{"id": e.id, "type": e.entry_type, "era": e.era, "content": e.content} for e in entries[-20:]]

    async def get_evolution_history(self) -> list[dict]:
        evolution_entries = [e for e in self._entries if e.entry_type == "evolution"]
        return [{"id": e.id, "era": e.era, "content": e.content} for e in evolution_entries[-20:]]

    async def get_institutional_memory(self) -> dict:
        memory_entries = [e for e in self._entries if e.entry_type == "memory"]
        return {"total_memories": len(memory_entries), "eras": list(set(e.era for e in memory_entries))}

    def get_entries(self, limit: int = 20) -> list[dict]:
        return [{"id": e.id, "type": e.entry_type, "era": e.era} for e in self._entries[-limit:]]
