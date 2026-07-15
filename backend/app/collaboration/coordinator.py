"""Human-AI Coordinator — Task distribution between humans and agents."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class CollaborationTask:
    id: str
    description: str
    assigned_to: str  # human or agent
    role: str
    status: str = "pending"
    result: dict = field(default_factory=dict)


class HumanAICoordinator:
    def __init__(self):
        self._tasks: list[CollaborationTask] = []
        self._counter = 0

    async def distribute_task(self, task: dict, team: list[dict]) -> dict:
        self._counter += 1
        required_skills = task.get("required_skills", [])

        best_match = None
        best_score = -1
        for member in team:
            member_skills = set(member.get("skills", []))
            matched = len(set(required_skills) & member_skills)
            score = matched / max(len(required_skills), 1) * member.get("proficiency", 0.5)
            if score > best_score:
                best_score = score
                best_match = member

        assignment = "agent" if best_match and best_match.get("type") == "agent" else "human"

        collab_task = CollaborationTask(
            id=f"task_{self._counter}",
            description=task.get("description", ""),
            assigned_to=assignment,
            role=best_match.get("role", "contributor") if best_match else "contributor",
        )
        self._tasks.append(collab_task)

        return {"task_id": collab_task.id, "assigned_to": assignment, "confidence": round(best_score, 2)}

    async def optimize_collaboration(self, team: list[dict]) -> dict:
        human_tasks = len([t for t in self._tasks if t.assigned_to == "human"])
        agent_tasks = len([t for t in self._tasks if t.assigned_to == "agent"])

        return {
            "total_tasks": len(self._tasks),
            "human_tasks": human_tasks,
            "agent_tasks": agent_tasks,
            "balance": "optimal" if abs(human_tasks - agent_tasks) < 5 else "needs_adjustment",
        }

    def get_tasks(self) -> list[dict]:
        return [{"id": t.id, "description": t.description, "assigned_to": t.assigned_to, "status": t.status} for t in self._tasks[-20:]]
