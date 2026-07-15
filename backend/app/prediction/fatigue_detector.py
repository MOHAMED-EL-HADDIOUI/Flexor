"""Fatigue Detector — Detect cognitive overload, declining engagement, burnout."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class FatigueSignal:
    signal_type: str
    severity: float
    description: str
    timestamp: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


class FatigueDetector:
    def __init__(self):
        self._signals: dict[str, list[FatigueSignal]] = {}

    async def detect_fatigue(self, user_id: str, context: dict) -> dict:
        signals = []

        session_duration = context.get("session_duration_minutes", 0)
        if session_duration > 60:
            signals.append(FatigueSignal(signal_type="extended_session", severity=0.7, description=f"Session duration {session_duration} minutes"))

        recent_scores = context.get("recent_scores", [])
        if len(recent_scores) >= 3:
            recent_avg = sum(recent_scores[-3:]) / 3
            older_avg = sum(recent_scores[-6:-3]) / 3 if len(recent_scores) >= 6 else recent_avg
            if recent_avg < older_avg - 10:
                signals.append(FatigueSignal(signal_type="declining_performance", severity=0.8, description="Performance declining"))

        activity_count = context.get("activity_count_today", 0)
        if activity_count > 10:
            signals.append(FatigueSignal(signal_type="high_volume", severity=0.6, description=f"{activity_count} activities today"))

        time_of_day = context.get("hour", 12)
        if time_of_day > 22 or time_of_day < 6:
            signals.append(FatigueSignal(signal_type="unusual_hours", severity=0.5, description="Activity during unusual hours"))

        if user_id not in self._signals:
            self._signals[user_id] = []
        self._signals[user_id].extend(signals)

        overall_severity = max([s.severity for s in signals], default=0)

        return {
            "fatigue_level": round(overall_severity, 2),
            "signals": [{"type": s.signal_type, "severity": s.severity, "description": s.description} for s in signals],
            "recommendation": self._get_recommendation(overall_severity),
        }

    async def detect_burnout_risk(self, user_id: str, context: dict) -> dict:
        risk_factors = []

        if context.get("days_since_last_activity", 0) > 14:
            risk_factors.append("Extended inactivity")
        if context.get("avg_score_trend", 0) < -5:
            risk_factors.append("Declining scores")
        if context.get("engagement_trend", 0) < -0.2:
            risk_factors.append("Reduced engagement")

        risk = min(0.95, len(risk_factors) * 0.25)

        return {
            "burnout_risk": round(risk, 2),
            "level": "high" if risk > 0.7 else "medium" if risk > 0.4 else "low",
            "factors": risk_factors,
        }

    def _get_recommendation(self, severity: float) -> str:
        if severity > 0.7:
            return "Take a break. Resume tomorrow with a lighter session."
        elif severity > 0.4:
            return "Consider taking a short break before continuing."
        else:
            return "No fatigue detected. Keep up the good work!"

    def get_signals(self, user_id: str) -> list[dict]:
        return [{"type": s.signal_type, "severity": s.severity} for s in self._signals.get(user_id, [])[-20:]]
