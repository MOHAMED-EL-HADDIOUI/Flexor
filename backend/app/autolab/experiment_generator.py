"""Experiment Generator — Automatically create hypotheses and design experiments."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ExperimentDesign:
    name: str
    hypothesis: str
    variants: list[dict]
    primary_metric: str
    secondary_metrics: list[str]
    target_sample_size: int
    estimated_duration_days: int


class ExperimentGenerator:
    def __init__(self):
        self._experiments: list[ExperimentDesign] = []
        self._hypotheses: list[dict] = []

    async def generate_hypothesis(self, context: dict) -> dict:
        weak_areas = context.get("weak_areas", [])
        recent_performance = context.get("recent_performance", [])

        hypothesis = {
            "id": f"hyp_{len(self._hypotheses) + 1}",
            "description": f"Improving {weak_areas[0] if weak_areas else 'engagement'} will increase overall performance",
            "metric": "overall_score",
            "current_baseline": sum(recent_performance) / len(recent_performance) if recent_performance else 50,
            "expected_improvement": 5.0,
        }

        self._hypotheses.append(hypothesis)
        return hypothesis

    async def design_experiment(self, hypothesis: dict) -> ExperimentDesign:
        design = ExperimentDesign(
            name=f"Experiment: {hypothesis['description'][:50]}",
            hypothesis=hypothesis["description"],
            variants=[
                {"name": "control", "weight": 1.0, "config": {}},
                {"name": "treatment", "weight": 1.0, "config": {"improvement": True}},
            ],
            primary_metric=hypothesis["metric"],
            secondary_metrics=["engagement", "retention"],
            target_sample_size=200,
            estimated_duration_days=14,
        )

        self._experiments.append(design)
        return design

    async def optimize_experiment(self, experiment: ExperimentDesign, current_results: dict) -> dict:
        sample_size = experiment.target_sample_size
        if current_results.get("effect_size", 0) < 0.1:
            sample_size = int(sample_size * 1.5)
        elif current_results.get("effect_size", 0) > 0.3:
            sample_size = int(sample_size * 0.7)

        return {
            "adjusted_sample_size": sample_size,
            "adjusted_duration": experiment.estimated_duration_days,
            "recommendation": "Continue" if current_results.get("p_value", 1) > 0.05 else "Stop - significant result",
        }

    def get_experiments(self) -> list[dict]:
        return [{"name": e.name, "hypothesis": e.hypothesis, "variants": len(e.variants), "sample_size": e.target_sample_size} for e in self._experiments]

    def get_hypotheses(self) -> list[dict]:
        return self._hypotheses
