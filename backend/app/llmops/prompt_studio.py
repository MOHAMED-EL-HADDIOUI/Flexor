"""Prompt Studio — Editor, templates, versioning, variables, promotion, testing."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class PromptVersion:
    version: int
    content: str
    variables: list[str]
    metrics: dict[str, float] = field(default_factory=dict)
    status: str = "draft"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PromptStudio:
    def __init__(self):
        self._prompts: dict[str, list[PromptVersion]] = {}
        self._templates: dict[str, dict] = {}
        self._counter = 0

    def create_prompt(self, name: str, content: str, variables: list[str] | None = None) -> dict:
        if name not in self._prompts:
            self._prompts[name] = []
        version = len(self._prompts[name]) + 1
        prompt = PromptVersion(version=version, content=content, variables=variables or [])
        self._prompts[name].append(prompt)
        return {"name": name, "version": version, "variables": prompt.variables}

    def get_prompt(self, name: str, version: int | None = None) -> dict | None:
        versions = self._prompts.get(name, [])
        if not versions:
            return None
        if version:
            for v in versions:
                if v.version == version:
                    return {"name": name, "version": v.version, "content": v.content, "variables": v.variables}
        latest = versions[-1]
        return {"name": name, "version": latest.version, "content": latest.content, "variables": latest.variables}

    def render_prompt(self, name: str, **kwargs) -> str:
        prompt = self.get_prompt(name)
        if not prompt:
            return ""
        content = prompt["content"]
        for key, value in kwargs.items():
            content = content.replace(f"{{{key}}}", str(value))
        return content

    def rollback(self, name: str, version: int) -> dict:
        versions = self._prompts.get(name, [])
        for v in versions:
            if v.version == version:
                v.status = "active"
                return {"name": name, "rolled_back_to": version}
        return {"error": "Version not found"}

    def promote(self, name: str, version: int, environment: str) -> dict:
        versions = self._prompts.get(name, [])
        for v in versions:
            if v.version == version:
                v.status = f"promoted_{environment}"
                return {"name": name, "version": version, "environment": environment}
        return {"error": "Version not found"}

    def list_prompts(self) -> list[dict]:
        return [{"name": name, "versions": len(versions), "latest": versions[-1].version if versions else 0} for name, versions in self._prompts.items()]

    def register_template(self, name: str, content: str, variables: list[str]):
        self._templates[name] = {"content": content, "variables": variables}

    def get_templates(self) -> list[dict]:
        return [{"name": k, "variables": v["variables"]} for k, v in self._templates.items()]


prompt_studio = PromptStudio()
