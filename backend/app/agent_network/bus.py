"""Agent Communication Bus — Asynchronous messaging and task negotiation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import asyncio


@dataclass
class NetworkMessage:
    id: str
    sender: str
    receiver: str
    message_type: str  # task, result, negotiation, context
    payload: dict[str, Any]
    priority: str = "normal"
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class AgentCommunicationBus:
    def __init__(self):
        self._messages: list[NetworkMessage] = []
        self._subscribers: dict[str, list[str]] = {}
        self._counter = 0

    async def publish(self, sender: str, receiver: str, message_type: str, payload: dict, priority: str = "normal"):
        self._counter += 1
        msg = NetworkMessage(
            id=f"msg_{self._counter}",
            sender=sender,
            receiver=receiver,
            message_type=message_type,
            payload=payload,
            priority=priority,
        )
        self._messages.append(msg)

        if receiver in self._subscribers:
            for subscriber in self._subscribers[receiver]:
                await self._deliver(subscriber, msg)

    async def _deliver(self, subscriber: str, message: NetworkMessage):
        pass

    def subscribe(self, agent_id: str, topic: str):
        if topic not in self._subscribers:
            self._subscribers[topic] = []
        self._subscribers[topic].append(agent_id)

    def get_messages(self, agent_id: str | None = None, limit: int = 20) -> list[dict]:
        messages = self._messages
        if agent_id:
            messages = [m for m in messages if m.receiver == agent_id or m.sender == agent_id]
        return [{"id": m.id, "sender": m.sender, "receiver": m.receiver, "type": m.message_type, "priority": m.priority, "timestamp": m.timestamp.isoformat()} for m in messages[-limit:]]

    def negotiate_task(self, task: dict, agents: list[str]) -> dict:
        proposals = []
        for agent_id in agents:
            proposals.append({
                "agent_id": agent_id,
                "estimated_time": task.get("estimated_time", 60),
                "confidence": 0.8,
                "proposed_approach": "standard",
            })
        best = min(proposals, key=lambda p: p["estimated_time"])
        return {"task": task, "proposals": proposals, "selected": best["agent_id"]}

    def get_metrics(self) -> dict:
        return {"total_messages": len(self._messages), "subscribers": len(self._subscribers)}


agent_communication_bus = AgentCommunicationBus()
