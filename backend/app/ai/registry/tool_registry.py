"""Tool Registry — AI tool management."""
from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class AITool:
    name: str
    description: str
    parameters: dict[str, Any]
    handler: Callable | None = None
    category: str = "general"


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, AITool] = {}

    def register_tool(self, name: str, description: str, parameters: dict[str, Any], handler: Callable | None = None, category: str = "general") -> AITool:
        tool = AITool(name=name, description=description, parameters=parameters, handler=handler, category=category)
        self._tools[name] = tool
        return tool

    def get_tool(self, name: str) -> dict | None:
        tool = self._tools.get(name)
        if not tool:
            return None
        return {"name": tool.name, "description": tool.description, "parameters": tool.parameters, "category": tool.category}

    def list_tools(self, category: str | None = None) -> list[dict]:
        tools = list(self._tools.values())
        if category:
            tools = [t for t in tools if t.category == category]
        return [{"name": t.name, "description": t.description, "category": t.category} for t in tools]

    def get_tool_schemas(self) -> list[dict]:
        return [{"name": t.name, "description": t.description, "parameters": t.parameters} for t in self._tools.values()]


tool_registry = ToolRegistry()
