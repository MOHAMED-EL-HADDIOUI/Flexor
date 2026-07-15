"""Objective Engine — Define long-term objectives, prioritize collective goals, measure progress."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Objective:
    id: str
    name: str
    description: str
    priority: int  # 1-10
    progress: float = 0.0
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ObjectiveEngine:
    def __init__(self):
        self._objectives: list[Objective] = []
        self._counter = 0

    def create_objective(self, name: str, description: str, priority: int = 5) -> Objective:
        self._counter += 1
        objective = Objective(
            id=f"obj_{self._counter}",
            name=name,
            description=description,
            priority=priority,
        )
        self._objectives.append(objective)
        return objective

    def update_progress(self, objective_id: str, progress: float):
        for obj in self._objectives:
            if obj.id == objective_id:
                obj.progress = min(100, progress)
                if obj.progress >= 100:
                    obj.status = "completed"
                break

    def prioritize(self) -> list[dict]:
        active = [o for o in self._objectives if o.status == "active"]
        sorted_objs = sorted(active, key=lambda o: o.priority, reverse=True)
        return [{"id": o.id, "name": o.name, "priority": o.priority, "progress": o.progress} for o in sorted_objs]

    def measure_progress(self) -> dict:
        total = len(self._objectives)
        completed = len([o for o in self._objectives if o.status == "completed"])
        active = len([o for o in self._objectives if o.status == "active"])
        avg_progress = sum(o.progress for o in self._objectives) / max(total, 1)

        return {
            "total_objectives": total,
            "completed": completed,
            "active": active,
            "avg_progress": round(avg_progress, 1),
            "completion_rate": round(completed / max(total, 1) * 100, 1),
        }

    def get_objectives(self) -> list[dict]:
        return [{"id": o.id, "name": o.name, "priority": o.priority, "progress": o.progress, "status": o.status} for o in self._objectives]
