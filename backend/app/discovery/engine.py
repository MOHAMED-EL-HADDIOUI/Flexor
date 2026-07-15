"""Discovery Engine — Generate scientific hypotheses, design experiments, analyze discoveries."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class ScientificHypothesis:
    id: str
    statement: str
    variables: list[str]
    expected_outcome: str
    status: str = "proposed"
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Discovery:
    id: str
    finding: str
    evidence: list[str]
    confidence: float
    impact: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class DiscoveryEngine:
    def __init__(self):
        self._hypotheses: list[ScientificHypothesis] = []
        self._discoveries: list[Discovery] = []
        self._experiments: list[dict] = []
        self._counter = 0

    async def generate_hypothesis(self, context: dict) -> dict:
        self._counter += 1
        hypothesis = ScientificHypothesis(
            id=f"hyp_{self._counter}",
            statement=f"Hypothesis: {context.get('observation', 'unknown observation')}",
            variables=context.get("variables", []),
            expected_outcome=context.get("expected", "No specific outcome predicted"),
        )
        self._hypotheses.append(hypothesis)
        return {"id": hypothesis.id, "statement": hypothesis.statement, "variables": hypothesis.variables}

    async def design_experiment(self, hypothesis_id: str) -> dict:
        hypothesis = next((h for h in self._hypotheses if h.id == hypothesis_id), None)
        if not hypothesis:
            return {"error": "Hypothesis not found"}

        experiment = {
            "hypothesis_id": hypothesis_id,
            "design": "randomized_controlled_trial",
            "sample_size": 200,
            "duration_days": 14,
            "metrics": hypothesis.variables,
            "controls": ["baseline_performance"],
        }
        self._experiments.append(experiment)
        return {"experiment": experiment}

    async def analyze_results(self, experiment_data: dict) -> dict:
        p_value = experiment_data.get("p_value", 1.0)
        effect_size = experiment_data.get("effect_size", 0)

        significant = p_value < 0.05
        meaningful = effect_size > 0.2

        if significant and meaningful:
            self._counter += 1
            discovery = Discovery(
                id=f"disc_{self._counter}",
                finding=experiment_data.get("finding", "Significant result discovered"),
                evidence=[f"p={p_value}", f"effect_size={effect_size}"],
                confidence=round(min(0.9, 1 - p_value), 2),
                impact="high" if effect_size > 0.5 else "medium",
            )
            self._discoveries.append(discovery)

        return {
            "significant": significant,
            "meaningful": meaningful,
            "recommendation": "Publish" if significant and meaningful else "Replicate" if significant else "Revise",
            "confidence": round(min(0.9, 1 - p_value), 2),
        }

    def get_hypotheses(self) -> list[dict]:
        return [{"id": h.id, "statement": h.statement, "status": h.status} for h in self._hypotheses]

    def get_discoveries(self) -> list[dict]:
        return [{"id": d.id, "finding": d.finding, "confidence": d.confidence, "impact": d.impact} for d in self._discoveries]
