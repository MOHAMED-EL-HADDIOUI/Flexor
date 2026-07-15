"""Tool Registry — Built-in tools for AI agents."""
from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class ToolDefinition:
    name: str
    description: str
    parameters: dict[str, Any]
    category: str
    permissions: list[str] = field(default_factory=list)


BUILTIN_TOOLS = {
    "email": ToolDefinition(name="email", description="Send and read emails", parameters={"to": "string", "subject": "string", "body": "string"}, category="communication", permissions=["read", "write"]),
    "calendar": ToolDefinition(name="calendar", description="Manage calendar events", parameters={"action": "string", "title": "string", "date": "string"}, category="productivity", permissions=["read", "write"]),
    "search": ToolDefinition(name="search", description="Search across knowledge base", parameters={"query": "string", "limit": "integer"}, category="knowledge", permissions=["read"]),
    "documents": ToolDefinition(name="documents", description="Create and edit documents", parameters={"action": "string", "title": "string", "content": "string"}, category="knowledge", permissions=["read", "write"]),
    "github": ToolDefinition(name="github", description="Interact with GitHub", parameters={"action": "string", "repo": "string"}, category="development", permissions=["read"]),
    "jira": ToolDefinition(name="jira", description="Manage Jira issues", parameters={"action": "string", "project": "string"}, category="project_management", permissions=["read", "write"]),
    "slack": ToolDefinition(name="slack", description="Send Slack messages", parameters={"channel": "string", "message": "string"}, category="communication", permissions=["write"]),
    "notion": ToolDefinition(name="notion", description="Access Notion databases", parameters={"action": "string", "database": "string"}, category="knowledge", permissions=["read"]),
    "sql": ToolDefinition(name="sql", description="Execute SQL queries", parameters={"query": "string"}, category="data", permissions=["read"]),
    "rest_api": ToolDefinition(name="rest_api", description="Make REST API calls", parameters={"method": "string", "url": "string", "body": "object"}, category="integration", permissions=["read", "write"]),
    "webhook": ToolDefinition(name="webhook", description="Send webhook notifications", parameters={"url": "string", "payload": "object"}, category="integration", permissions=["write"]),
}


class ToolRegistry:
    def __init__(self):
        self._tools: dict[str, ToolDefinition] = dict(BUILTIN_TOOLS)
        self._custom_tools: dict[str, ToolDefinition] = {}

    def register_tool(self, name: str, description: str, parameters: dict[str, Any], category: str = "custom", permissions: list[str] | None = None):
        tool = ToolDefinition(name=name, description=description, parameters=parameters, category=category, permissions=permissions or ["read"])
        self._custom_tools[name] = tool

    def get_tool(self, name: str) -> dict | None:
        tool = self._tools.get(name) or self._custom_tools.get(name)
        if not tool:
            return None
        return {"name": tool.name, "description": tool.description, "parameters": tool.parameters, "category": tool.category, "permissions": tool.permissions}

    def list_tools(self, category: str | None = None) -> list[dict]:
        all_tools = list(self._tools.values()) + list(self._custom_tools.values())
        if category:
            all_tools = [t for t in all_tools if t.category == category]
        return [{"name": t.name, "description": t.description, "category": t.category} for t in all_tools]

    def check_permission(self, tool_name: str, required_permission: str) -> bool:
        tool = self._tools.get(tool_name) or self._custom_tools.get(tool_name)
        if not tool:
            return False
        return required_permission in tool.permissions


tool_registry = ToolRegistry()
