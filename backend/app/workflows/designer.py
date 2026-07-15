"""Workflow Designer — Visual workflow editor, nodes, branches, loops, templates."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class WorkflowNode:
    id: str
    node_type: str  # action, condition, loop, delay, approval, agent
    name: str
    config: dict = field(default_factory=dict)
    next_nodes: list[str] = field(default_factory=list)


@dataclass
class WorkflowDefinition:
    id: str
    name: str
    description: str
    nodes: list[WorkflowNode]
    version: int = 1
    status: str = "draft"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class WorkflowDesigner:
    def __init__(self):
        self._workflows: dict[str, WorkflowDefinition] = {}
        self._templates: dict[str, dict] = {}
        self._counter = 0

    async def create_workflow(self, name: str, description: str, nodes: list[dict] | None = None) -> dict:
        self._counter += 1
        workflow_nodes = []
        for i, node_data in enumerate(nodes or []):
            workflow_nodes.append(WorkflowNode(id=f"node_{i}", node_type=node_data.get("type", "action"), name=node_data.get("name", f"Step {i+1}"), config=node_data.get("config", {})))

        workflow = WorkflowDefinition(id=f"wf_{self._counter}", name=name, description=description, nodes=workflow_nodes)
        self._workflows[workflow.id] = workflow
        return {"workflow_id": workflow.id, "name": name, "nodes": len(workflow_nodes)}

    async def add_node(self, workflow_id: str, node_type: str, name: str, config: dict | None = None) -> dict:
        workflow = self._workflows.get(workflow_id)
        if not workflow:
            return {"error": "Workflow not found"}
        node_id = f"node_{len(workflow.nodes)}"
        node = WorkflowNode(id=node_id, node_type=node_type, name=name, config=config or {})
        workflow.nodes.append(node)
        return {"node_id": node_id, "type": node_type, "name": name}

    async def create_from_template(self, template_name: str, customizations: dict | None = None) -> dict:
        template = self._templates.get(template_name)
        if not template:
            return {"error": "Template not found"}
        return await self.create_workflow(template["name"], template["description"], template.get("nodes", []))

    def register_template(self, name: str, description: str, nodes: list[dict]):
        self._templates[name] = {"name": name, "description": description, "nodes": nodes}

    def get_workflow(self, workflow_id: str) -> dict | None:
        wf = self._workflows.get(workflow_id)
        if not wf:
            return None
        return {"id": wf.id, "name": wf.name, "description": wf.description, "nodes": [{"id": n.id, "type": n.node_type, "name": n.name} for n in wf.nodes], "version": wf.version, "status": wf.status}

    def list_workflows(self) -> list[dict]:
        return [{"id": w.id, "name": w.name, "nodes": len(w.nodes), "status": w.status} for w in self._workflows.values()]

    def list_templates(self) -> list[dict]:
        return [{"name": t["name"], "description": t["description"], "nodes": len(t.get("nodes", []))} for t in self._templates.values()]


workflow_designer = WorkflowDesigner()
