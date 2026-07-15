"""Agent Framework — Reusable enterprise agents with goals, tools, memory."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentDefinition:
    id: str
    name: str
    agent_type: str
    goals: list[str]
    tools: list[str]
    permissions: list[str]
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


AGENT_TEMPLATES = {
    "research": {"name": "Research Agent", "goals": ["Find information", "Analyze data"], "tools": ["search", "web_fetch"], "permissions": ["read"]},
    "meeting_assistant": {"name": "Meeting Assistant", "goals": ["Summarize meetings", "Extract action items"], "tools": ["calendar", "documents"], "permissions": ["read", "write"]},
    "knowledge": {"name": "Knowledge Assistant", "goals": ["Organize knowledge", "Find connections"], "tools": ["search", "documents"], "permissions": ["read"]},
    "documentation": {"name": "Documentation Agent", "goals": ["Generate docs", "Review content"], "tools": ["documents", "search"], "permissions": ["read", "write"]},
    "support": {"name": "Support Agent", "goals": ["Answer questions", "Resolve issues"], "tools": ["search", "knowledge"], "permissions": ["read"]},
    "project": {"name": "Project Assistant", "goals": ["Track progress", "Manage tasks"], "tools": ["projects", "calendar"], "permissions": ["read", "write"]},
    "analytics": {"name": "Analytics Assistant", "goals": ["Analyze data", "Generate reports"], "tools": ["analytics", "reports"], "permissions": ["read"]},
    "coding": {"name": "Coding Assistant", "goals": ["Review code", "Suggest improvements"], "tools": ["github", "search"], "permissions": ["read"]},
}


class AgentFramework:
    def __init__(self):
        self._agents: dict[str, AgentDefinition] = {}
        self._execution_history: list[dict] = []
        self._counter = 0

    async def create_agent(self, name: str, agent_type: str, goals: list[str] | None = None, tools: list[str] | None = None) -> dict:
        template = AGENT_TEMPLATES.get(agent_type, {})
        self._counter += 1
        agent = AgentDefinition(
            id=f"agent_{self._counter}",
            name=name,
            agent_type=agent_type,
            goals=goals or template.get("goals", []),
            tools=tools or template.get("tools", []),
            permissions=template.get("permissions", ["read"]),
        )
        self._agents[agent.id] = agent
        return {"agent_id": agent.id, "name": name, "type": agent_type, "tools": agent.tools}

    async def execute_agent(self, agent_id: str, task: str, context: dict | None = None) -> dict:
        agent = self._agents.get(agent_id)
        if not agent:
            return {"error": "Agent not found"}

        result = {
            "agent_id": agent_id,
            "task": task,
            "status": "completed",
            "output": f"Agent '{agent.name}' completed task: {task}",
            "tools_used": agent.tools[:2],
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        self._execution_history.append(result)
        return result

    def get_agent(self, agent_id: str) -> dict | None:
        agent = self._agents.get(agent_id)
        if not agent:
            return None
        return {"id": agent.id, "name": agent.name, "type": agent_type, "goals": agent.goals, "tools": agent.tools, "status": agent.status}

    def list_agents(self) -> list[dict]:
        return [{"id": a.id, "name": a.name, "type": a.agent_type, "tools": len(a.tools), "status": a.status} for a in self._agents.values()]

    def get_execution_history(self, limit: int = 20) -> list[dict]:
        return self._execution_history[-limit:]

    def get_agent_templates(self) -> list[dict]:
        return [{"type": k, "name": v["name"], "tools": v["tools"]} for k, v in AGENT_TEMPLATES.items()]


agent_framework = AgentFramework()
