"""Knowledge Transfer Engine — Optimize teaching, mentoring, expertise transfer."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class TransferSession:
    id: str
    mentor_id: str
    mentee_id: str
    topic: str
    duration_minutes: int
    effectiveness: float = 0.0


class KnowledgeTransferEngine:
    def __init__(self):
        self._sessions: list[TransferSession] = []
        self._counter = 0

    async def create_transfer_session(self, mentor_id: str, mentee_id: str, topic: str) -> dict:
        self._counter += 1
        session = TransferSession(id=f"ts_{self._counter}", mentor_id=mentor_id, mentee_id=mentee_id, topic=topic, duration_minutes=30)
        self._sessions.append(session)
        return {"session_id": session.id, "mentor": mentor_id, "mentee": mentee_id, "topic": topic}

    async def record_outcome(self, session_id: str, effectiveness: float, knowledge_transferred: float) -> dict:
        session = next((s for s in self._sessions if s.id == session_id), None)
        if not session:
            return {"error": "Session not found"}

        session.effectiveness = effectiveness
        return {"session_id": session_id, "effectiveness": round(effectiveness, 2), "knowledge_transferred": round(knowledge_transferred, 2)}

    async def find_mentors(self, expertise: str) -> list[dict]:
        mentor_scores = {}
        for session in self._sessions:
            if session.topic.lower() == expertise.lower():
                mentor_scores[session.mentor_id] = mentor_scores.get(session.mentor_id, 0) + session.effectiveness

        return [{"mentor_id": mid, "score": round(score, 2)} for mid, score in sorted(mentor_scores.items(), key=lambda x: x[1], reverse=True)]

    def get_sessions(self, limit: int = 20) -> list[dict]:
        return [{"id": s.id, "mentor": s.mentor_id, "mentee": s.mentee_id, "topic": s.topic, "effectiveness": round(s.effectiveness, 2)} for s in self._sessions[-limit:]]
