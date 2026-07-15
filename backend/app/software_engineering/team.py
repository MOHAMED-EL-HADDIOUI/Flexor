"""Autonomous Development Team — AI engineering agents for collaborative implementation."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


ENGINEERING_AGENTS = {
    "software_architect": {"name": "Software Architect", "capabilities": ["architecture_design", "system_design", "adr_management"], "skills": ["design_patterns", "scalability", "documentation"]},
    "backend_engineer": {"name": "Backend Engineer", "capabilities": ["api_development", "database_design", "business_logic"], "skills": ["python", "sql", "async"]},
    "frontend_engineer": {"name": "Frontend Engineer", "capabilities": ["ui_development", "component_design", "state_management"], "skills": ["react", "typescript", "css"]},
    "mobile_engineer": {"name": "Mobile Engineer", "capabilities": ["mobile_development", "cross_platform"], "skills": ["react_native", "flutter", "swift"]},
    "data_engineer": {"name": "Data Engineer", "capabilities": ["data_pipelines", "etl", "database_optimization"], "skills": ["sql", "python", "spark"]},
    "ml_engineer": {"name": "ML/LLM Engineer", "capabilities": ["model_training", "fine_tuning", "inference"], "skills": ["pytorch", "transformers", "mlops"]},
    "devops_engineer": {"name": "DevOps Engineer", "capabilities": ["ci_cd", "infrastructure", "monitoring"], "skills": ["docker", "kubernetes", "terraform"]},
    "qa_engineer": {"name": "QA Engineer", "capabilities": ["test_generation", "automation", "performance_testing"], "skills": ["pytest", "playwright", "k6"]},
    "security_engineer": {"name": "Security Engineer", "capabilities": ["security_scanning", "penetration_testing", "compliance"], "skills": ["owasp", "bandit", "snyk"]},
    "technical_writer": {"name": "Technical Writer", "capabilities": ["documentation", "api_docs", "user_guides"], "skills": ["markdown", "openapi", "diagrams"]},
}


class AutonomousDevTeam:
    def __init__(self):
        self._team: dict[str, dict] = {}
        self._tasks: list[dict] = []
        self._memory: dict[str, list[dict]] = {}
        self._counter = 0

    def assemble_team(self, project_type: str) -> list[dict]:
        if project_type == "web_app":
            roles = ["software_architect", "backend_engineer", "frontend_engineer", "qa_engineer", "devops_engineer"]
        elif project_type == "api_service":
            roles = ["software_architect", "backend_engineer", "data_engineer", "qa_engineer"]
        elif project_type == "mobile_app":
            roles = ["software_architect", "mobile_engineer", "qa_engineer"]
        else:
            roles = ["software_architect", "backend_engineer", "qa_engineer"]

        team = []
        for role in roles:
            agent = ENGINEERING_AGENTS.get(role, {})
            team.append({"role": role, "name": agent.get("name", role), "capabilities": agent.get("capabilities", [])})
        return team

    async def assign_task(self, task: dict, team: list[dict]) -> dict:
        self._counter += 1
        required = task.get("required_capabilities", [])
        best_match = None
        best_score = -1

        for member in team:
            member_caps = set(member.get("capabilities", []))
            matched = len(set(required) & member_caps)
            score = matched / max(len(required), 1)
            if score > best_score:
                best_score = score
                best_match = member

        return {
            "task_id": f"task_{self._counter}",
            "assigned_to": best_match.get("role", "unknown") if best_match else "unassigned",
            "confidence": round(best_score, 2),
        }

    async def collaborate(self, task: dict, team: list[dict]) -> dict:
        assigned = await self.assign_task(task, team)
        return {
            "task": task.get("description", ""),
            "primary_assignee": assigned["assigned_to"],
            "team_size": len(team),
            "estimated_completion": "2 hours",
        }

    def store_memory(self, team_id: str, key: str, value: Any):
        if team_id not in self._memory:
            self._memory[team_id] = []
        self._memory[team_id].append({"key": key, "value": value, "timestamp": datetime.now(timezone.utc).isoformat()})

    def get_memory(self, team_id: str, limit: int = 20) -> list[dict]:
        return self._memory.get(team_id, [])[-limit:]

    def get_team_stats(self) -> dict:
        return {"total_agents": len(ENGINEERING_AGENTS), "active_teams": 0, "tasks_completed": len(self._tasks)}
