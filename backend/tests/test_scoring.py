import pytest
from app.services.scoring import _get_level, _calculate_xp, CognitiveLevel


def test_level_progression():
    assert _get_level(0) == CognitiveLevel.beginner
    assert _get_level(500) == CognitiveLevel.explorer
    assert _get_level(2000) == CognitiveLevel.thinker
    assert _get_level(5000) == CognitiveLevel.strategist
    assert _get_level(15000) == CognitiveLevel.mastermind


def test_level_boundaries():
    assert _get_level(499) == CognitiveLevel.beginner
    assert _get_level(501) == CognitiveLevel.explorer
    assert _get_level(1999) == CognitiveLevel.explorer
    assert _get_level(2001) == CognitiveLevel.thinker
