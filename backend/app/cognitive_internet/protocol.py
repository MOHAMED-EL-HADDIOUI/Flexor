"""Cognitive Protocol — Define communication between humans, AIs, and organizations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ProtocolMessage:
    id: str
    sender_type: str  # human, ai, organization
    sender_id: str
    receiver_type: str
    receiver_id: str
    message_type: str
    content: dict[str, Any]
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class CognitiveProtocol:
    def __init__(self):
        self._messages: list[ProtocolMessage] = []
        self._handlers: dict[str, callable] = {}
        self._counter = 0

    async def send_message(self, sender_type: str, sender_id: str, receiver_type: str, receiver_id: str, message_type: str, content: dict) -> dict:
        self._counter += 1
        msg = ProtocolMessage(
            id=f"msg_{self._counter}",
            sender_type=sender_type,
            sender_id=sender_id,
            receiver_type=receiver_type,
            receiver_id=receiver_id,
            message_type=message_type,
            content=content,
        )
        self._messages.append(msg)
        return {"message_id": msg.id, "status": "sent"}

    def register_handler(self, message_type: str, handler: callable):
        self._handlers[message_type] = handler

    def get_messages(self, limit: int = 20) -> list[dict]:
        return [{"id": m.id, "sender": f"{m.sender_type}:{m.sender_id}", "receiver": f"{m.receiver_type}:{m.receiver_id}", "type": m.message_type} for m in self._messages[-limit:]]

    def get_stats(self) -> dict:
        return {"total_messages": len(self._messages), "handlers": len(self._handlers)}
