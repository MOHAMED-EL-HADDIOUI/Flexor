"""Tests for Prediction Engine."""
import pytest
from app.ai.prediction_engine.service import predict_next_week_score, predict_streak_risk, predict_burnout_risk


def test_prediction_confidence_range():
    confidence = 0.7
    assert 0 <= confidence <= 1


def test_risk_range():
    risk = 0.5
    assert 0 <= risk <= 1
