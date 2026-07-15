"""Tests for Cognitive Profile Engine."""
import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from app.ai.cognitive_profile.service import (
    get_or_create_profile,
    update_profile_after_attempt,
    get_cognitive_profile,
    get_dimension_summary,
    CATEGORY_DIMENSION_MAP,
    DIFFICULTY_WEIGHTS,
)


def test_category_dimension_map():
    assert "coding" in CATEGORY_DIMENSION_MAP
    assert "writing" in CATEGORY_DIMENSION_MAP
    assert "critical_thinking" in CATEGORY_DIMENSION_MAP
    assert len(CATEGORY_DIMENSION_MAP) == 12


def test_difficulty_weights():
    assert DIFFICULTY_WEIGHTS["easy"] < DIFFICULTY_WEIGHTS["medium"]
    assert DIFFICULTY_WEIGHTS["medium"] < DIFFICULTY_WEIGHTS["hard"]
    assert DIFFICULTY_WEIGHTS["hard"] < DIFFICULTY_WEIGHTS["expert"]


def test_difficulty_weights_values():
    assert DIFFICULTY_WEIGHTS["easy"] == 0.7
    assert DIFFICULTY_WEIGHTS["medium"] == 1.0
    assert DIFFICULTY_WEIGHTS["hard"] == 1.3
    assert DIFFICULTY_WEIGHTS["expert"] == 1.6
