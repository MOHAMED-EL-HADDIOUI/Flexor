"""Architecture Designer — Convert requirements into architecture, generate diagrams, recommend stacks."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


TECH_STACKS = {
    "web_app": {"frontend": ["React", "Next.js", "Vue", "Svelte"], "backend": ["FastAPI", "Django", "Express", "NestJS"], "database": ["PostgreSQL", "MongoDB", "Redis"], "deployment": ["Docker", "Kubernetes", "Vercel"]},
    "mobile_app": {"frontend": ["React Native", "Flutter", "Swift", "Kotlin"], "backend": ["FastAPI", "Django"], "database": ["PostgreSQL", "SQLite"]},
    "api_service": {"backend": ["FastAPI", "Express", "gRPC"], "database": ["PostgreSQL", "MongoDB", "Redis"], "deployment": ["Docker", "Kubernetes"]},
    "data_platform": {"backend": ["Python", "Spark"], "database": ["PostgreSQL", "ClickHouse", "S3"], "deployment": ["Docker", "Kubernetes"]},
}


class ArchitectureDesigner:
    def __init__(self):
        self._designs: list[dict] = []
        self._adrs: list[dict] = []

    async def design_architecture(self, requirements: dict) -> dict:
        project_type = requirements.get("type", "web_app")
        stack = TECH_STACKS.get(project_type, TECH_STACKS["web_app"])

        design = {
            "project_type": project_type,
            "recommended_stack": stack,
            "components": self._generate_components(requirements),
            "estimated_complexity": self._estimate_complexity(requirements),
            "estimated_effort": self._estimate_effort(requirements),
        }
        self._designs.append(design)
        return design

    async def generate_c4_diagram(self, architecture: dict) -> dict:
        return {
            "diagram_type": "C4",
            "levels": ["context", "container", "component", "code"],
            "components": architecture.get("components", []),
            "generated_at": datetime.now(timezone.utc).isoformat(),
        }

    async def generate_uml(self, architecture: dict) -> dict:
        return {
            "diagram_type": "UML",
            "types": ["class", "sequence", "use_case"],
            "components": architecture.get("components", []),
            "generated_at": datetime.now(timezone.utc).isoformat(),
        }

    async def recommend_stack(self, requirements: dict) -> dict:
        project_type = requirements.get("type", "web_app")
        stack = TECH_STACKS.get(project_type, TECH_STACKS["web_app"])
        return {"project_type": project_type, "stack": stack, "confidence": 0.85}

    async def create_adr(self, title: str, decision: str, context: str, consequences: list[str]) -> dict:
        self._counter = getattr(self, '_counter', 0) + 1
        adr = {"id": f"adr_{self._counter}", "title": title, "decision": decision, "context": context, "consequences": consequences, "created_at": datetime.now(timezone.utc).isoformat()}
        self._adrs.append(adr)
        return adr

    def _generate_components(self, requirements: dict) -> list[dict]:
        return [
            {"name": "API Gateway", "type": "gateway", "technology": "FastAPI"},
            {"name": "Business Logic", "type": "service", "technology": "Python"},
            {"name": "Database", "type": "data", "technology": "PostgreSQL"},
            {"name": "Cache", "type": "data", "technology": "Redis"},
            {"name": "Frontend", "type": "ui", "technology": "React"},
        ]

    def _estimate_complexity(self, requirements: dict) -> str:
        features = len(requirements.get("features", []))
        if features > 20: return "high"
        if features > 10: return "medium"
        return "low"

    def _estimate_effort(self, requirements: dict) -> dict:
        features = len(requirements.get("features", []))
        return {"weeks": features * 2, "developers": max(1, features // 5)}

    def get_designs(self) -> list[dict]:
        return [{"type": d["project_type"], "complexity": d["estimated_complexity"], "effort": d["estimated_effort"]} for d in self._designs]

    def get_adrs(self) -> list[dict]:
        return self._adrs[-20:]
