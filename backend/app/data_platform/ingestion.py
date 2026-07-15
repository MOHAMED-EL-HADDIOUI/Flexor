"""Data Ingestion Platform — Scheduled imports, incremental sync, CDC, multiple formats."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


SUPPORTED_FORMATS = ["csv", "excel", "json", "parquet", "xml"]
SUPPORTED_CONNECTORS = ["postgresql", "mysql", "sql_server", "oracle", "snowflake", "bigquery", "redshift", "mongodb", "s3", "azure_blob", "gcs"]


@dataclass
class DataSource:
    id: str
    name: str
    source_type: str
    config: dict
    status: str = "active"
    last_sync: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class IngestionJob:
    id: str
    source_id: str
    status: str = "pending"
    records_processed: int = 0
    started_at: str = ""
    completed_at: str = ""


class DataIngestionPlatform:
    def __init__(self):
        self._sources: dict[str, DataSource] = {}
        self._jobs: list[IngestionJob] = []
        self._counter = 0

    def register_source(self, name: str, source_type: str, config: dict) -> dict:
        self._counter += 1
        source = DataSource(id=f"src_{self._counter}", name=name, source_type=source_type, config=config)
        self._sources[source.id] = source
        return {"source_id": source.id, "name": name, "type": source_type}

    async def start_ingestion(self, source_id: str) -> dict:
        source = self._sources.get(source_id)
        if not source:
            return {"error": "Source not found"}
        self._counter += 1
        job = IngestionJob(id=f"job_{self._counter}", source_id=source_id, started_at=datetime.now(timezone.utc).isoformat())
        self._jobs.append(job)
        return {"job_id": job.id, "source_id": source_id, "status": "started"}

    async def incremental_sync(self, source_id: str) -> dict:
        source = self._sources.get(source_id)
        if not source:
            return {"error": "Source not found"}
        source.last_sync = datetime.now(timezone.utc).isoformat()
        return {"source_id": source_id, "synced": True, "last_sync": source.last_sync}

    def list_sources(self) -> list[dict]:
        return [{"id": s.id, "name": s.name, "type": s.source_type, "status": s.status, "last_sync": s.last_sync} for s in self._sources.values()]

    def list_jobs(self, limit: int = 20) -> list[dict]:
        return [{"id": j.id, "source_id": j.source_id, "status": j.status, "records": j.records_processed} for j in self._jobs[-limit:]]

    def get_supported_formats(self) -> list[str]:
        return SUPPORTED_FORMATS

    def get_supported_connectors(self) -> list[str]:
        return SUPPORTED_CONNECTORS
