"""Knowledge Workspace — Notes, notebooks, documents, tags, backlinks."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Note:
    id: str
    user_id: str
    title: str
    content: str
    tags: list[str] = field(default_factory=list)
    backlinks: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class KnowledgeWorkspace:
    def __init__(self):
        self._notes: dict[str, Note] = {}
        self._counter = 0

    async def create_note(self, user_id: str, title: str, content: str, tags: list[str] | None = None) -> dict:
        self._counter += 1
        note = Note(id=f"note_{self._counter}", user_id=user_id, title=title, content=content, tags=tags or [])
        self._notes[note.id] = note
        return {"note_id": note.id, "title": title, "tags": note.tags}

    async def update_note(self, note_id: str, title: str | None = None, content: str | None = None, tags: list[str] | None = None) -> dict:
        note = self._notes.get(note_id)
        if not note:
            return {"error": "Note not found"}
        if title is not None:
            note.title = title
        if content is not None:
            note.content = content
        if tags is not None:
            note.tags = tags
        note.updated_at = datetime.now(timezone.utc)
        return {"note_id": note_id, "updated": True}

    async def add_backlink(self, note_id: str, linked_note_id: str):
        note = self._notes.get(note_id)
        if note and linked_note_id not in note.backlinks:
            note.backlinks.append(linked_note_id)

    async def search_notes(self, query: str | None = None, tags: list[str] | None = None) -> list[dict]:
        notes = list(self._notes.values())
        if query:
            query_lower = query.lower()
            notes = [n for n in notes if query_lower in n.title.lower() or query_lower in n.content.lower()]
        if tags:
            notes = [n for n in notes if any(t in n.tags for t in tags)]
        return [{"id": n.id, "title": n.title, "tags": n.tags, "backlinks": len(n.backlinks), "updated_at": n.updated_at.isoformat()} for n in notes]

    def get_note(self, note_id: str) -> dict | None:
        note = self._notes.get(note_id)
        if not note:
            return None
        return {"id": note.id, "title": note.title, "content": note.content, "tags": note.tags, "backlinks": note.backlinks}

    def get_notes(self, user_id: str) -> list[dict]:
        notes = [n for n in self._notes.values() if n.user_id == user_id]
        return [{"id": n.id, "title": n.title, "tags": n.tags, "updated_at": n.updated_at.isoformat()} for n in notes]

    def get_tag_cloud(self, user_id: str) -> dict:
        tags = {}
        for note in self._notes.values():
            if note.user_id == user_id:
                for tag in note.tags:
                    tags[tag] = tags.get(tag, 0) + 1
        return tags
