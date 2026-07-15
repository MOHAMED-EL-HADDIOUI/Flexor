"""Evaluation Metrics — Accuracy, hallucination, faithfulness, relevance."""
from dataclasses import dataclass
from typing import Any


@dataclass
class EvaluationResult:
    accuracy: float
    hallucination_rate: float
    faithfulness: float
    relevance: float
    precision: float
    recall: float
    latency_ms: float
    cost_usd: float


class EvaluationMetrics:
    def __init__(self):
        self._results: list[EvaluationResult] = []

    def evaluate(self, predicted: str, reference: str, context: str = "", latency_ms: float = 0, cost_usd: float = 0) -> EvaluationResult:
        accuracy = self._compute_accuracy(predicted, reference)
        hallucination = self._detect_hallucination(predicted, context)
        faithfulness = self._compute_faithfulness(predicted, context)
        relevance = self._compute_relevance(predicted, context)
        precision = self._compute_precision(predicted, reference)
        recall = self._compute_recall(predicted, reference)

        result = EvaluationResult(
            accuracy=accuracy,
            hallucination_rate=hallucination,
            faithfulness=faithfulness,
            relevance=relevance,
            precision=precision,
            recall=recall,
            latency_ms=latency_ms,
            cost_usd=cost_usd,
        )
        self._results.append(result)
        return result

    def _compute_accuracy(self, predicted: str, reference: str) -> float:
        pred_words = set(predicted.lower().split())
        ref_words = set(reference.lower().split())
        if not ref_words:
            return 0.0
        overlap = len(pred_words & ref_words)
        return min(1.0, overlap / len(ref_words))

    def _detect_hallucination(self, predicted: str, context: str) -> float:
        pred_words = set(predicted.lower().split())
        ctx_words = set(context.lower().split()) if context else set()
        if not pred_words:
            return 0.0
        unsupported = len(pred_words - ctx_words) / len(pred_words) if ctx_words else 0.5
        return min(1.0, unsupported)

    def _compute_faithfulness(self, predicted: str, context: str) -> float:
        if not context:
            return 0.5
        pred_words = set(predicted.lower().split())
        ctx_words = set(context.lower().split())
        if not ctx_words:
            return 0.0
        supported = len(pred_words & ctx_words)
        return min(1.0, supported / len(pred_words)) if pred_words else 0.0

    def _compute_relevance(self, predicted: str, context: str) -> float:
        return self._compute_accuracy(predicted, context) if context else 0.5

    def _compute_precision(self, predicted: str, reference: str) -> float:
        return self._compute_accuracy(predicted, reference)

    def _compute_recall(self, predicted: str, reference: str) -> float:
        return self._compute_accuracy(reference, predicted)

    def get_aggregate(self) -> dict:
        if not self._results:
            return {}
        n = len(self._results)
        return {
            "accuracy": round(sum(r.accuracy for r in self._results) / n, 3),
            "hallucination_rate": round(sum(r.hallucination_rate for r in self._results) / n, 3),
            "faithfulness": round(sum(r.faithfulness for r in self._results) / n, 3),
            "relevance": round(sum(r.relevance for r in self._results) / n, 3),
            "avg_latency_ms": round(sum(r.latency_ms for r in self._results) / n, 1),
            "total_evaluations": n,
        }

    def get_results(self, limit: int = 20) -> list[dict]:
        return [{"accuracy": round(r.accuracy, 3), "hallucination": round(r.hallucination_rate, 3), "faithfulness": round(r.faithfulness, 3), "latency_ms": r.latency_ms} for r in self._results[-limit:]]
