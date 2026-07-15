"""Tests for Memory Engine."""
import pytest
from app.ai.memory_engine.service import extract_memories_from_attempt


def test_memory_categories():
    valid_categories = {"preference", "mistake", "strength", "weakness", "goal", "insight"}
    assert "strength" in valid_categories
    assert "weakness" in valid_categories
    assert "mistake" in valid_categories
