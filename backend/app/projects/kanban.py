"""Kanban Board — Visual task management."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class KanbanColumn:
    id: str
    name: str
    task_ids: list[str] = field(default_factory=list)


class KanbanBoard:
    def __init__(self):
        self._boards: dict[str, list[KanbanColumn]] = {}
        self._counter = 0

    def create_board(self, board_id: str, columns: list[str] | None = None):
        cols = columns or ["To Do", "In Progress", "Done"]
        self._boards[board_id] = [KanbanColumn(id=f"col_{i}", name=name) for i, name in enumerate(cols)]

    def add_task(self, board_id: str, column_id: str, task_id: str):
        board = self._boards.get(board_id)
        if board:
            for col in board:
                if col.id == column_id:
                    col.task_ids.append(task_id)
                    break

    def move_task(self, board_id: str, task_id: str, from_column: str, to_column: str):
        board = self._boards.get(board_id)
        if board:
            for col in board:
                if col.id == from_column and task_id in col.task_ids:
                    col.task_ids.remove(task_id)
                if col.id == to_column:
                    col.task_ids.append(task_id)

    def get_board(self, board_id: str) -> dict | None:
        board = self._boards.get(board_id)
        if not board:
            return None
        return {"id": board_id, "columns": [{"id": c.id, "name": c.name, "tasks": c.task_ids} for c in board]}

    def list_boards(self) -> list[dict]:
        return [{"id": bid, "columns": len(board)} for bid, board in self._boards.items()]
