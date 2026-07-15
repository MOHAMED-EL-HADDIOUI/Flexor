"""Code Generation Engine — Multi-language generation, CRUD, APIs, migrations."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


SUPPORTED_LANGUAGES = ["python", "typescript", "javascript", "go", "rust", "java", "sql"]


class CodeGenerationEngine:
    def __init__(self):
        self._generated: list[dict] = []

    async def generate_crud(self, entity: dict, language: str = "python") -> dict:
        self._counter = getattr(self, '_counter', 0) + 1
        name = entity.get("name", "Entity")
        fields = entity.get("fields", [])

        code = f"# Generated {name} CRUD for {language}\n"
        code += f"class {name}:\n"
        for field_def in fields:
            code += f"    {field_def.get('name', 'field')}: {field_def.get('type', 'str')}\n"

        self._generated.append({"type": "crud", "entity": name, "language": language, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"entity": name, "language": language, "code": code, "fields": len(fields)}

    async def generate_api(self, spec: dict, language: str = "python") -> dict:
        endpoints = spec.get("endpoints", [])
        code = f"# Generated API for {spec.get('name', 'API')}\n"
        for endpoint in endpoints:
            method = endpoint.get("method", "GET")
            path = endpoint.get("path", "/")
            code += f"@router.{method.lower()}(\"{path}\")\nasync def {path.replace('/', '_').strip('_')}():\n    pass\n\n"

        self._generated.append({"type": "api", "endpoints": len(endpoints), "language": language, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"endpoints": len(endpoints), "language": language, "code": code}

    async def generate_migration(self, tables: list[dict], database: str = "postgresql") -> dict:
        code = f"# Generated migration for {database}\n"
        for table in tables:
            code += f"op.create_table(\n    \"{table.get('name', 'table')}\",\n"
            for col in table.get("columns", []):
                code += f"    sa.Column(\"{col.get('name', 'col')}\", {col.get('type', 'sa.String(255)')}),\n"
            code += ")\n\n"

        self._generated.append({"type": "migration", "tables": len(tables), "database": database, "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"tables": len(tables), "database": database, "code": code}

    async def generate_documentation(self, project: dict) -> dict:
        code = f"# {project.get('name', 'Project')} Documentation\n\n"
        code += f"## Overview\n{project.get('description', 'No description')}\n\n"
        code += "## Architecture\n\n"
        for component in project.get("components", []):
            code += f"- {component}\n"

        self._generated.append({"type": "documentation", "project": project.get("name", "unknown"), "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"project": project.get("name"), "sections": len(project.get("components", [])), "code": code}

    async def suggest_refactoring(self, code_metrics: dict) -> list[dict]:
        suggestions = []
        if code_metrics.get("complexity", 0) > 10:
            suggestions.append({"type": "reduce_complexity", "priority": "high", "description": "Break down complex functions"})
        if code_metrics.get("duplication", 0) > 0.2:
            suggestions.append({"type": "reduce_duplication", "priority": "medium", "description": "Extract common patterns"})
        if code_metrics.get("test_coverage", 100) < 80:
            suggestions.append({"type": "improve_coverage", "priority": "high", "description": "Add missing tests"})
        return suggestions

    def get_generated(self) -> list[dict]:
        return self._generated[-20:]

    def get_supported_languages(self) -> list[str]:
        return SUPPORTED_LANGUAGES
