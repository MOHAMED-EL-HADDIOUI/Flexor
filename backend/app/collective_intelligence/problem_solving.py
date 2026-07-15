"""Problem Solving Network — Route global challenges, business problems, scientific problems."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Problem:
    id: str
    problem_type: str  # global, business, scientific
    description: str
    required_capabilities: list[str]
    status: str = "open"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ProblemSolvingNetwork:
    def __init__(self):
        self._problems: list[Problem] = []
        self._solutions: list[dict] = []
        self._counter = 0

    async def submit_problem(self, problem_type: str, description: str, required_capabilities: list[str]) -> dict:
        self._counter += 1
        problem = Problem(
            id=f"prob_{self._counter}",
            problem_type=problem_type,
            description=description,
            required_capabilities=required_capabilities,
        )
        self._problems.append(problem)
        return {"problem_id": problem.id, "type": problem_type, "status": "open"}

    async def route_problem(self, problem_id: str, available_resources: list[dict]) -> dict:
        problem = next((p for p in self._problems if p.id == problem_id), None)
        if not problem:
            return {"error": "Problem not found"}

        matched = []
        for resource in available_resources:
            resource_caps = set(resource.get("capabilities", []))
            overlap = len(set(problem.required_capabilities) & resource_caps)
            if overlap > 0:
                matched.append({"resource": resource.get("name", ""), "match_score": round(overlap / max(len(problem.required_capabilities), 1), 2)})

        matched.sort(key=lambda m: m["match_score"], reverse=True)

        return {"problem_id": problem_id, "matched_resources": matched[:5], "strategy": "collaborative" if len(matched) > 3 else "focused"}

    async def solve_problem(self, problem_id: str, solution: dict) -> dict:
        problem = next((p for p in self._problems if p.id == problem_id), None)
        if not problem:
            return {"error": "Problem not found"}

        problem.status = "solved"
        self._solutions.append({
            "problem_id": problem_id,
            "solution": solution,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

        return {"problem_id": problem_id, "status": "solved", "solution": solution}

    def list_problems(self, problem_type: str | None = None) -> list[dict]:
        problems = self._problems
        if problem_type:
            problems = [p for p in problems if p.problem_type == problem_type]
        return [{"id": p.id, "type": p.problem_type, "description": p.description[:100], "status": p.status} for p in problems[-20:]]

    def get_solutions(self) -> list[dict]:
        return self._solutions[-20:]
