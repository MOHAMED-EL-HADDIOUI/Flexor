import pytest
from app.services.evaluation import evaluate_answer
from app.models.challenge import Challenge, ChallengeCategory, Difficulty, AnswerType


def make_challenge(**kwargs):
    defaults = {
        "title": "Test Challenge",
        "description": "Test",
        "category": ChallengeCategory.writing,
        "difficulty": Difficulty.easy,
        "time_limit_seconds": 300,
        "prompt": "Test prompt",
        "expected_answer_type": AnswerType.text,
        "sample_solution": "The quick brown fox jumps over the lazy dog",
    }
    defaults.update(kwargs)
    return Challenge(**defaults)


def test_empty_answer():
    challenge = make_challenge()
    result = evaluate_answer("", challenge, 60, 300)
    assert result["overall_score"] == 0.0


def test_good_answer():
    challenge = make_challenge()
    answer = "The quick brown fox jumps over the lazy dog. This is a well-structured response that addresses the prompt directly. Because it covers all the key points, I believe this is a complete answer."
    result = evaluate_answer(answer, challenge, 120, 300)
    assert result["overall_score"] > 50
    assert result["accuracy_score"] > 0


def test_speed_score():
    challenge = make_challenge()
    result = evaluate_answer("Test answer with enough content to score", challenge, 50, 300)
    assert result["speed_score"] == 100.0

    result2 = evaluate_answer("Test answer with enough content to score", challenge, 200, 300)
    assert result2["speed_score"] < 100.0


def test_reasoning_markers():
    challenge = make_challenge()
    answer = "First, I analyzed the problem. Because the data showed a pattern, I concluded that the answer is 42. Therefore, the result is correct."
    result = evaluate_answer(answer, challenge, 120, 300)
    assert result["reasoning_score"] > 50


def test_feedback_generated():
    challenge = make_challenge()
    result = evaluate_answer("This is a test answer with some content.", challenge, 100, 300)
    assert len(result["feedback"]) > 0
