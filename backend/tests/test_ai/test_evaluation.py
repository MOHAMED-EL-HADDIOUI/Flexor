"""Tests for AI Evaluation Engine."""
import pytest
from app.ai.evaluation_engine.service import evaluate_answer_ai, _normalize_ai_result
from app.ai.evaluation_engine.provider import LocalProvider


class MockChallenge:
    def __init__(self, sample_solution=None, prompt="Test prompt"):
        self.sample_solution = sample_solution
        self.prompt = prompt


@pytest.mark.asyncio
async def test_evaluate_answer_fallback():
    challenge = MockChallenge(sample_solution="The answer is 42")
    result = await evaluate_answer_ai(
        db=None,
        answer="The answer is 42",
        challenge=challenge,
        time_taken=60,
        time_limit=300,
    )
    assert "accuracy_score" in result
    assert "reasoning_score" in result
    assert "overall_score" in result
    assert 0 <= result["overall_score"] <= 100


def test_normalize_ai_result():
    result = {
        "accuracy_score": 80,
        "reasoning_quality": 70,
        "creativity": 60,
        "clarity": 75,
        "independence": 85,
        "overall_score": 75,
        "feedback": "Good work",
        "improvements": ["Be more specific"],
    }
    normalized = _normalize_ai_result(result, time_taken=60, time_limit=300)
    assert normalized["accuracy_score"] == 80
    assert normalized["reasoning_score"] == 70
    assert normalized["originality_score"] == 60
    assert normalized["confidence_score"] == 85
    assert normalized["feedback"] == "Good work"
    assert normalized["breakdown"]["ai_powered"] is True


def test_normalize_ai_result_clamping():
    result = {"accuracy_score": 150, "reasoning_quality": -10}
    normalized = _normalize_ai_result(result, 100, 300)
    assert normalized["accuracy_score"] == 100
    assert normalized["reasoning_score"] == 0


def test_normalize_ai_result_missing_fields():
    result = {}
    normalized = _normalize_ai_result(result, 100, 300)
    assert normalized["accuracy_score"] == 50
    assert normalized["overall_score"] == 50


def test_local_provider():
    provider = LocalProvider()
    assert provider is not None
