"""Job Manager — Long-running jobs, background execution, progress updates."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class Job:
    id: str
    name: str
    job_type: str  # workflow, batch, scheduled, cron
    status: str = "pending"
    progress: float = 0.0
    result: dict = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class JobManager:
    def __init__(self):
        self._jobs: dict[str, Job] = {}
        self._counter = 0

    async def create_job(self, name: str, job_type: str = "workflow") -> dict:
        self._counter += 1
        job = Job(id=f"job_{self._counter}", name=name, job_type=job_type)
        self._jobs[job.id] = job
        return {"job_id": job.id, "name": name, "type": job_type}

    async def start_job(self, job_id: str) -> dict:
        job = self._jobs.get(job_id)
        if not job:
            return {"error": "Job not found"}
        job.status = "running"
        return {"job_id": job_id, "status": "running"}

    async def update_progress(self, job_id: str, progress: float) -> dict:
        job = self._jobs.get(job_id)
        if not job:
            return {"error": "Job not found"}
        job.progress = min(100, progress)
        if job.progress >= 100:
            job.status = "completed"
        return {"job_id": job_id, "progress": job.progress}

    async def complete_job(self, job_id: str, result: dict | None = None) -> dict:
        job = self._jobs.get(job_id)
        if not job:
            return {"error": "Job not found"}
        job.status = "completed"
        job.progress = 100
        job.result = result or {}
        return {"job_id": job_id, "status": "completed"}

    async def fail_job(self, job_id: str, error: str) -> dict:
        job = self._jobs.get(job_id)
        if not job:
            return {"error": "Job not found"}
        job.status = "failed"
        job.result = {"error": error}
        return {"job_id": job_id, "status": "failed"}

    def list_jobs(self, status: str | None = None) -> list[dict]:
        jobs = list(self._jobs.values())
        if status:
            jobs = [j for j in jobs if j.status == status]
        return [{"id": j.id, "name": j.name, "type": j.job_type, "status": j.status, "progress": j.progress} for j in jobs[-20:]]

    def get_job(self, job_id: str) -> dict | None:
        job = self._jobs.get(job_id)
        if not job:
            return None
        return {"id": job.id, "name": job.name, "type": job.job_type, "status": job.status, "progress": job.progress, "result": job.result}

    def get_metrics(self) -> dict:
        statuses = {}
        for j in self._jobs.values():
            statuses[j.status] = statuses.get(j.status, 0) + 1
        return {"total_jobs": len(self._jobs), "by_status": statuses}
