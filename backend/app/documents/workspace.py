"""Document Workspace — Rich text, markdown, version history, sharing."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Document:
    id: str
    title: str
    content: str
    owner_id: str
    workspace_id: str
    version: int = 1
    format: str = "markdown"
    shared_with: list[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class DocumentVersion:
    version: int
    content: str
    author: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DocumentWorkspace:
    def __init__(self):
        self._documents: dict[str, Document] = {}
        self._versions: dict[str, list[DocumentVersion]] = {}
        self._counter = 0

    async def create_document(self, title: str, content: str, owner_id: str, workspace_id: str, format: str = "markdown") -> dict:
        self._counter += 1
        doc = Document(id=f"doc_{self._counter}", title=title, content=content, owner_id=owner_id, workspace_id=workspace_id, format=format)
        self._documents[doc.id] = doc
        self._versions[doc.id] = [DocumentVersion(version=1, content=content, author=owner_id)]
        return {"document_id": doc.id, "title": title, "version": 1}

    async def update_document(self, document_id: str, content: str, author: str) -> dict:
        doc = self._documents.get(document_id)
        if not doc:
            return {"error": "Document not found"}
        doc.version += 1
        doc.content = content
        doc.updated_at = datetime.now(timezone.utc)
        self._versions[document_id].append(DocumentVersion(version=doc.version, content=content, author=author))
        return {"document_id": document_id, "version": doc.version}

    async def get_version_history(self, document_id: str) -> list[dict]:
        versions = self._versions.get(document_id, [])
        return [{"version": v.version, "author": v.author, "created_at": v.created_at.isoformat()} for v in versions[-10:]]

    async def share_document(self, document_id: str, user_id: str) -> dict:
        doc = self._documents.get(document_id)
        if not doc:
            return {"error": "Document not found"}
        if user_id not in doc.shared_with:
            doc.shared_with.append(user_id)
        return {"document_id": document_id, "shared_with": len(doc.shared_with)}

    def get_document(self, document_id: str) -> dict | None:
        doc = self._documents.get(document_id)
        if not doc:
            return None
        return {"id": doc.id, "title": doc.title, "content": doc.content, "version": doc.version, "format": doc.format, "owner": doc.owner_id, "shared_with": len(doc.shared_with)}

    def list_documents(self, workspace_id: str) -> list[dict]:
        docs = [d for d in self._documents.values() if d.workspace_id == workspace_id]
        return [{"id": d.id, "title": d.title, "version": d.version, "format": d.format, "updated_at": d.updated_at.isoformat()} for d in docs]
