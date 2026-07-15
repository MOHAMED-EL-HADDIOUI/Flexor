"""Tests for Scoring Engine."""
import pytest
from app.ai.scoring_engine.service import WEIGHTS, DIFFICULTY_MULTIPLIERS


def test_weights_sum_to_one():
    total = sum(WEIGHTS.values())
    assert abs(total - 1.0) < 0.01


def test_difficulty_multipliers():
    assert DIFFICULTY_MULTIPLIERS["easy"] < DIFFICULTY_MULTIPLIERS["medium"]
    assert DIFFICULTY_MULTIPLIERS["medium"] < DIFFICULTY_MULTIPLIERS["hard"]
    assert DIFFICULTY_MULTIPLIERS["hard"] < DIFFICULTY_MULTIPLIERS["expert"]


def test_weight_keys():
    expected_keys = {
        "completion_rate", "accuracy", "consistency", "difficulty",
        "improvement", "retention", "time_efficiency", "diversity", "confidence"
    }
    assert set(WEIGHTS.keys()) == expected_keys
