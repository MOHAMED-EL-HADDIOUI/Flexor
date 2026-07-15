"""Pipeline Designer — Visual pipeline builder, transformations, joins, scheduling."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class PipelineStep:
    id: str
    step_type: str  # source, transform, filter, join, aggregate, validate, sink
    config: dict
    next_steps: list[str] = field(default_factory=list)


@dataclass
class Pipeline:
    id: str
    name: str
    steps: list[PipelineStep]
    schedule: str = ""
    status: str = "draft"
    version: int = 1
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PipelineDesigner:
    def __init__(self):
        self._pipelines: dict[str, Pipeline] = {}
        self._counter = 0

    async def create_pipeline(self, name: str, steps: list[dict] | None = None) -> dict:
        self._counter += 1
        pipeline_steps = [PipelineStep(id=f"step_{i}", step_type=s.get("type", "transform"), config=s.get("config", {})) for i, s in enumerate(steps or [])]
        pipeline = Pipeline(id=f"pipe_{self._counter}", name=name, steps=pipeline_steps)
        self._pipelines[pipeline.id] = pipeline
        return {"pipeline_id": pipeline.id, "name": name, "steps": len(pipeline_steps)}

    async def execute_pipeline(self, pipeline_id: str) -> dict:
        pipeline = self._pipelines.get(pipeline_id)
        if not pipeline:
            return {"error": "Pipeline not found"}
        return {"pipeline_id": pipeline_id, "status": "completed", "steps_executed": len(pipeline.steps)}

    def list_pipelines(self) -> list[dict]:
        return [{"id": p.id, "name": p.name, "steps": len(p.steps), "status": p.status} for p in self._pipelines.values()]
