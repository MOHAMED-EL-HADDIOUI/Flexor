"""Project Manager — Projects, milestones, tasks, subtasks, dependencies."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Project:
    id: str
    name: str
    workspace_id: str
    owner_id: str
    status: str = "active"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Task:
    id: str
    project_id: str
    title: str
    description: str = ""
    status: str = "todo"
    priority: str = "medium"
    assignee: str = ""
    parent_id: str | None = None
    dependencies: list[str] = field(default_factory=list)
    due_date: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class ProjectManager:
    def __init__(self):
        self._projects: dict[str, Project] = {}
        self._tasks: dict[str, Task] = {}
        self._counter = 0

    async def create_project(self, name: str, workspace_id: str, owner_id: str) -> dict:
        self._counter += 1
        project = Project(id=f"proj_{self._counter}", name=name, workspace_id=workspace_id, owner_id=owner_id)
        self._projects[project.id] = project
        return {"project_id": project.id, "name": name}

    async def create_task(self, project_id: str, title: str, description: str = "", priority: str = "medium", assignee: str = "", parent_id: str | None = None) -> dict:
        self._counter += 1
        task = Task(id=f"task_{self._counter}", project_id=project_id, title=title, description=description, priority=priority, assignee=assignee, parent_id=parent_id)
        self._tasks[task.id] = task
        return {"task_id": task.id, "title": title, "priority": priority}

    async def update_task_status(self, task_id: str, status: str) -> dict:
        task = self._tasks.get(task_id)
        if not task:
            return {"error": "Task not found"}
        task.status = status
        return {"task_id": task_id, "status": status}

    async def add_dependency(self, task_id: str, dependency_id: str) -> dict:
        task = self._tasks.get(task_id)
        if not task:
            return {"error": "Task not found"}
        if dependency_id not in task.dependencies:
            task.dependencies.append(dependency_id)
        return {"task_id": task_id, "dependencies": len(task.dependencies)}

    def get_project(self, project_id: str) -> dict | None:
        project = self._projects.get(project_id)
        if not project:
            return None
        tasks = [t for t in self._tasks.values() if t.project_id == project_id]
        return {"id": project.id, "name": project.name, "tasks": len(tasks), "todo": len([t for t in tasks if t.status == "todo"]), "in_progress": len([t for t in tasks if t.status == "in_progress"]), "done": len([t for t in tasks if t.status == "done"])}

    def get_tasks(self, project_id: str, status: str | None = None) -> list[dict]:
        tasks = [t for t in self._tasks.values() if t.project_id == project_id]
        if status:
            tasks = [t for t in tasks if t.status == status]
        return [{"id": t.id, "title": t.title, "status": t.status, "priority": t.priority, "assignee": t.assignee, "due_date": t.due_date} for t in tasks]

    def get_user_tasks(self, user_id: str) -> list[dict]:
        tasks = [t for t in self._tasks.values() if t.assignee == user_id]
        return [{"id": t.id, "project_id": t.project_id, "title": t.title, "status": t.status, "priority": t.priority} for t in tasks]

    def get_project_stats(self) -> dict:
        return {"total_projects": len(self._projects), "total_tasks": len(self._tasks), "todo": len([t for t in self._tasks.values() if t.status == "todo"]), "in_progress": len([t for t in self._tasks.values() if t.status == "in_progress"]), "done": len([t for t in self._tasks.values() if t.status == "done"])}
