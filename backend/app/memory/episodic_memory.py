"""Episodic Memory — Store interactions, achievements, failures, learning moments."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Episode:
    id: str
    episode_type: str  # interaction, achievement, failure, learning_moment
    content: dict[str, Any]
    emotional_valence: float = 0.0  # -1 to 1
    importance: float = 0.5
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    context: dict[str, Any] = field(default_factory=dict)


class EpisodicMemory:
    def __init__(self):
        self._episodes: list[Episode] = []
        self._counter = 0

    def store_episode(self, episode_type: str, content: dict[str, Any], importance: float = 0.5, emotional_valence: float = 0.0, context: dict | None = None):
        self._counter += 1
        episode = Episode(
            id=f"ep_{self._counter}",
            episode_type=episode_type,
            content=content,
            importance=importance,
            emotional_valence=emotional_valence,
            context=context or {},
        )
        self._episodes.append(episode)

    def retrieve_recent(self, limit: int = 10, episode_type: str | None = None) -> list[dict]:
        episodes = self._episodes
        if episode_type:
            episodes = [e for e in episodes if e.episode_type == episode_type]
        episodes.sort(key=lambda e: e.timestamp, reverse=True)
        return [{"id": e.id, "type": e.episode_type, "content": e.content, "importance": e.importance, "valence": e.emotional_valence} for e in episodes[:limit]]

    def retrieve_by_importance(self, limit: int = 10) -> list[dict]:
        sorted_episodes = sorted(self._episodes, key=lambda e: e.importance, reverse=True)
        return [{"id": e.id, "type": e.episode_type, "content": e.content, "importance": e.importance} for e in sorted_episodes[:limit]]

    def get_stats(self) -> dict:
        types = {}
        for e in self._episodes:
            types[e.episode_type] = types.get(e.episode_type, 0) + 1
        return {"total_episodes": len(self._episodes), "by_type": types}
