"""Institution Manager — Create research institutions, companies, educational institutions, governance institutions."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Institution:
    id: str
    name: str
    institution_type: str  # research, company, educational, governance
    agents: list[str] = field(default_factory=list)
    goals: list[str] = field(default_factory=list)
    metrics: dict[str, float] = field(default_factory=dict)
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class InstitutionManager:
    def __init__(self):
        self._institutions: dict[str, Institution] = {}
        self._counter = 0

    def create_institution(self, name: str, institution_type: str, goals: list[str] | None = None) -> Institution:
        self._counter += 1
        institution = Institution(id=f"inst_{self._counter}", name=name, institution_type=institution_type, goals=goals or [])
        self._institutions[institution.id] = institution
        return institution

    def add_agent(self, institution_id: str, agent_id: str):
        institution = self._institutions.get(institution_id)
        if institution and agent_id not in institution.agents:
            institution.agents.append(agent_id)

    def get_institution(self, institution_id: str) -> dict | None:
        inst = self._institutions.get(institution_id)
        if not inst:
            return None
        return {"id": inst.id, "name": inst.name, "type": inst.institution_type, "agents": len(inst.agents), "goals": len(inst.goals), "status": inst.status}

    def list_institutions(self, institution_type: str | None = None) -> list[dict]:
        institutions = list(self._institutions.values())
        if institution_type:
            institutions = [i for i in institutions if i.institution_type == institution_type]
        return [{"id": i.id, "name": i.name, "type": i.institution_type, "agents": len(i.agents)} for i in institutions]

    def get_stats(self) -> dict:
        types = {}
        for i in self._institutions.values():
            types[i.institution_type] = types.get(i.institution_type, 0) + 1
        return {"total_institutions": len(self._institutions), "by_type": types}
