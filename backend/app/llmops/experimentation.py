"""Prompt Experimentation — A/B testing, optimization, traffic splitting."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
import hashlib


@dataclass
class PromptExperiment:
    id: str
    name: str
    variants: list[dict]
    traffic_split: dict[str, float]
    status: str = "running"
    results: dict = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class PromptExperimentation:
    def __init__(self):
        self._experiments: dict[str, PromptExperiment] = {}
        self._counter = 0

    def create_experiment(self, name: str, variants: list[dict], traffic_split: dict[str, float] | None = None) -> dict:
        self._counter += 1
        if not traffic_split:
            split = 1.0 / len(variants)
            traffic_split = {v.get("name", f"variant_{i}"): split for i, v in enumerate(variants)}

        experiment = PromptExperiment(id=f"exp_{self._counter}", name=name, variants=variants, traffic_split=traffic_split)
        self._experiments[experiment.id] = experiment
        return {"experiment_id": experiment.id, "name": name, "variants": len(variants)}

    def assign_variant(self, experiment_id: str, user_id: str) -> str:
        experiment = self._experiments.get(experiment_id)
        if not experiment:
            return "control"
        hash_val = int(hashlib.md5(f"{experiment_id}:{user_id}".encode()).hexdigest(), 16) % 100
        cumulative = 0
        for variant_name, split in experiment.traffic_split.items():
            cumulative += split * 100
            if hash_val < cumulative:
                return variant_name
        return list(experiment.traffic_split.keys())[-1]

    def record_outcome(self, experiment_id: str, variant: str, outcome: float):
        experiment = self._experiments.get(experiment_id)
        if experiment:
            if variant not in experiment.results:
                experiment.results[variant] = {"count": 0, "total_outcome": 0}
            experiment.results[variant]["count"] += 1
            experiment.results[variant]["total_outcome"] += outcome

    def get_results(self, experiment_id: str) -> dict:
        experiment = self._experiments.get(experiment_id)
        if not experiment:
            return {"error": "Experiment not found"}
        variant_results = {}
        for variant, data in experiment.results.items():
            avg = data["total_outcome"] / max(data["count"], 1)
            variant_results[variant] = {"count": data["count"], "avg_outcome": round(avg, 4)}

        best = max(variant_results.items(), key=lambda x: x[1]["avg_outcome"]) if variant_results else ("none", {"avg_outcome": 0})
        return {"experiment_id": experiment_id, "variants": variant_results, "winner": best[0]}

    def list_experiments(self) -> list[dict]:
        return [{"id": e.id, "name": e.name, "variants": len(e.variants), "status": e.status} for e in self._experiments.values()]


prompt_experimentation = PromptExperimentation()
