"""Agent Personality Engine — Define behavior, specialization, communication style."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class AgentPersonality:
    agent_id: str
    behavior: str  # analytical, creative, collaborative, autonomous
    specialization: str
    communication_style: str  # formal, casual, technical, empathetic
    traits: dict[str, float] = field(default_factory=dict)


class AgentPersonalityEngine:
    def __init__(self):
        self._personalities: dict[str, AgentPersonality] = {}

    def define_personality(self, agent_id: str, behavior: str, specialization: str, communication_style: str, traits: dict | None = None) -> AgentPersonality:
        personality = AgentPersonality(
            agent_id=agent_id,
            behavior=behavior,
            specialization=specialization,
            communication_style=communication_style,
            traits=traits or {},
        )
        self._personalities[agent_id] = personality
        return personality

    def get_personality(self, agent_id: str) -> dict | None:
        p = self._personalities.get(agent_id)
        if not p:
            return None
        return {
            "agent_id": p.agent_id,
            "behavior": p.behavior,
            "specialization": p.specialization,
            "communication_style": p.communication_style,
            "traits": p.traits,
        }

    def match_agents(self, required_behavior: str, required_specialization: str) -> list[dict]:
        matches = []
        for agent_id, p in self._personalities.items():
            behavior_match = p.behavior == required_behavior
            spec_match = p.specialization == required_specialization
            if behavior_match or spec_match:
                score = (1 if behavior_match else 0.5) + (1 if spec_match else 0.5)
                matches.append({"agent_id": agent_id, "score": round(score / 2, 2), "behavior": p.behavior, "specialization": p.specialization})
        return sorted(matches, key=lambda x: x["score"], reverse=True)

    def list_personalities(self) -> list[dict]:
        return [{"agent_id": p.agent_id, "behavior": p.behavior, "specialization": p.specialization} for p in self._personalities.values()]
