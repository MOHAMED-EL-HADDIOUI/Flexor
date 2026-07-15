"""Evaluation Platform — Benchmarks, automated evals, human review, pairwise comparison."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class EvaluationResult:
    id: str
    model: str
    prompt_version: int
    metrics: dict[str, float]
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class EvaluationPlatform:
    def __init__(self):
        self._benchmarks: dict[str, list[dict]] = {}
        self._results: list[EvaluationResult] = []
        self._counter = 0

    def register_benchmark(self, name: str, test_cases: list[dict]):
        self._benchmarks[name] = test_cases

    async def run_evaluation(self, benchmark_name: str, model_name: str, provider) -> dict:
        benchmark = self._benchmarks.get(benchmark_name, [])
        results = []
        for case in benchmark:
            try:
                start = datetime.now(timezone.utc)
                response = await provider.chat([{"role": "user", "content": case.get("input", "")}])
                latency = (datetime.now(timezone.utc) - start).total_seconds() * 1000
                results.append({"input": case.get("input", "")[:50], "latency_ms": round(latency, 1), "success": True})
            except Exception as e:
                results.append({"input": case.get("input", "")[:50], "success": False, "error": str(e)})

        self._counter += 1
        eval_result = EvaluationResult(
            id=f"eval_{self._counter}",
            model=model_name,
            prompt_version=1,
            metrics={"success_rate": len([r for r in results if r["success"]]) / max(len(results), 1) * 100},
        )
        self._results.append(eval_result)

        return {"benchmark": benchmark_name, "model": model_name, "total_cases": len(results), "successes": len([r for r in results if r["success"]]), "avg_latency": round(sum(r.get("latency_ms", 0) for r in results) / max(len(results), 1), 1)}

    def get_results(self, limit: int = 20) -> list[dict]:
        return [{"id": r.id, "model": r.model, "metrics": r.metrics, "timestamp": r.timestamp.isoformat()} for r in self._results[-limit:]]

    def list_benchmarks(self) -> list[dict]:
        return [{"name": k, "cases": len(v)} for k, v in self._benchmarks.items()]


evaluation_platform = EvaluationPlatform()
