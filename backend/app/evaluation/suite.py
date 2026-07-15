"""Evaluation Suite — Benchmark datasets, regression, A/B comparison."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class BenchmarkDataset:
    name: str
    questions: list[dict]
    expected_answers: list[dict]


class EvaluationSuite:
    def __init__(self):
        self._datasets: dict[str, BenchmarkDataset] = {}
        self._evaluations: list[dict] = []

    def register_dataset(self, name: str, questions: list[dict], expected_answers: list[dict]):
        self._datasets[name] = BenchmarkDataset(name=name, questions=questions, expected_answers=expected_answers)

    async def run_benchmark(self, dataset_name: str, evaluator) -> dict:
        dataset = self._datasets.get(dataset_name)
        if not dataset:
            return {"error": "Dataset not found"}

        results = []
        for q, expected in zip(dataset.questions, dataset.expected_answers):
            result = await evaluator(q, expected)
            results.append(result)

        avg_score = sum(r.get("score", 0) for r in results) / max(len(results), 1)
        return {
            "dataset": dataset_name,
            "total_questions": len(results),
            "avg_score": round(avg_score, 3),
            "results": results,
        }

    async def compare_models(self, model_a_evaluator, model_b_evaluator, test_cases: list[dict]) -> dict:
        results_a = []
        results_b = []
        for case in test_cases:
            result_a = await model_a_evaluator(case)
            result_b = await model_b_evaluator(case)
            results_a.append(result_a)
            results_b.append(result_b)

        avg_a = sum(r.get("score", 0) for r in results_a) / max(len(results_a), 1)
        avg_b = sum(r.get("score", 0) for r in results_b) / max(len(results_b), 1)

        return {
            "model_a_avg": round(avg_a, 3),
            "model_b_avg": round(avg_b, 3),
            "winner": "model_a" if avg_a > avg_b else "model_b" if avg_b > avg_a else "tie",
            "total_cases": len(test_cases),
        }

    def list_datasets(self) -> list[dict]:
        return [{"name": d.name, "questions": len(d.questions)} for d in self._datasets.values()]
