"""Prompt Registry — Versioned prompt management."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class PromptVersion:
    version: str
    template: str
    variables: list[str]
    metrics: dict[str, float] = field(default_factory=dict)
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PromptRegistry:
    def __init__(self):
        self._prompts: dict[str, list[PromptVersion]] = {}

    def register_prompt(self, name: str, template: str, variables: list[str] | None = None) -> PromptVersion:
        if name not in self._prompts:
            self._prompts[name] = []
        version = f"v{len(self._prompts[name]) + 1}"
        prompt = PromptVersion(version=version, template=template, variables=variables or [])
        self._prompts[name].append(prompt)
        return prompt

    def get_prompt(self, name: str, version: str | None = None) -> dict | None:
        versions = self._prompts.get(name, [])
        if not versions:
            return None
        if version:
            for v in versions:
                if v.version == version:
                    return {"name": name, "version": v.version, "template": v.template, "variables": v.variables}
        latest = versions[-1]
        return {"name": name, "version": latest.version, "template": latest.template, "variables": latest.variables}

    def render_prompt(self, name: str, **kwargs) -> str:
        prompt = self.get_prompt(name)
        if not prompt:
            return ""
        template = prompt["template"]
        for key, value in kwargs.items():
            template = template.replace(f"{{{key}}}", str(value))
        return template

    def update_metrics(self, name: str, version: str, metrics: dict[str, float]):
        versions = self._prompts.get(name, [])
        for v in versions:
            if v.version == version:
                v.metrics.update(metrics)
                break

    def list_prompts(self) -> list[dict]:
        return [{"name": name, "versions": len(versions), "latest": versions[-1].version if versions else None} for name, versions in self._prompts.items()]

    def get_versions(self, name: str) -> list[dict]:
        return [{"version": v.version, "variables": v.variables, "status": v.status, "metrics": v.metrics} for v in self._prompts.get(name, [])]


prompt_registry = PromptRegistry()
