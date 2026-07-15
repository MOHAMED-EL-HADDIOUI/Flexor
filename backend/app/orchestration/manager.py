"""Agent Manager — Agent lifecycle management and communication."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import asyncio


@dataclass
class AgentMessage:
    sender: str
    receiver: str
    task: str
    context: dict[str, Any] = field(default_factory=dict)
    priority: str = "normal"
    result: dict[str, Any] = field(default_factory=dict)
    confidence: float = 0.0
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Agent:
    id: str
    name: str
    agent_type: str
    status: str = "idle"
    capabilities: list[str] = field(default_factory=list)
    memory: dict[str, Any] = field(default_factory=dict)
    metrics: dict[str, int] = field(default_factory=dict)


class AgentManager:
    def __init__(self):
        self._agents: dict[str, Agent] = {}
        self._message_queue: list[AgentMessage] = []
        self._completed_tasks: list[dict] = []

    def register_agent(self, agent_id: str, name: str, agent_type: str, capabilities: list[str]) -> Agent:
        agent = Agent(id=agent_id, name=name, agent_type=agent_type, capabilities=capabilities)
        self._agents[agent_id] = agent
        return agent

    def get_agent(self, agent_id: str) -> Agent | None:
        return self._agents.get(agent_id)

    def list_agents(self) -> list[dict]:
        return [{"id": a.id, "name": a.name, "type": a.agent_type, "status": a.status, "capabilities": a.capabilities} for a in self._agents.values()]

    async def send_message(self, message: AgentMessage):
        self._message_queue.append(message)
        receiver = self._agents.get(message.receiver)
        if receiver:
            receiver.status = "processing"

    async def process_messages(self):
        while self._message_queue:
            message = self._message_queue.pop(0)
            receiver = self._agents.get(message.receiver)
            if receiver:
                receiver.metrics["tasks_completed"] = receiver.metrics.get("tasks_completed", 0) + 1
                receiver.status = "idle"
                self._completed_tasks.append({
                    "sender": message.sender,
                    "receiver": message.receiver,
                    "task": message.task,
                    "timestamp": message.timestamp.isoformat(),
                })

    def delegate_task(self, task_type: str, capabilities_required: list[str]) -> str | None:
        for agent in self._agents.values():
            if agent.status == "idle" and all(c in agent.capabilities for c in capabilities_required):
                return agent.id
        return None

    def get_metrics(self) -> dict:
        return {
            "total_agents": len(self._agents),
            "idle_agents": len([a for a in self._agents.values() if a.status == "idle"]),
            "active_agents": len([a for a in self._agents.values() if a.status != "idle"]),
            "completed_tasks": len(self._completed_tasks),
            "queue_size": len(self._message_queue),
        }


agent_manager = AgentManager()
