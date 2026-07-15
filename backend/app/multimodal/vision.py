"""Vision Analyzer — Analyze visual interaction patterns."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


@dataclass
class VisualPattern:
    pattern_type: str
    confidence: float
    description: str
    metadata: dict[str, Any] = field(default_factory=dict)


class VisionAnalyzer:
    def __init__(self):
        self._patterns: dict[str, list[VisualPattern]] = {}

    async def analyze_interaction(self, user_id: str, interaction_data: dict) -> dict:
        patterns = []

        if interaction_data.get("screen_time", 0) > 3600:
            patterns.append(VisualPattern(pattern_type="extended_session", confidence=0.8, description="Extended screen time detected"))

        if interaction_data.get("tab_switches", 0) > 20:
            patterns.append(VisualPattern(pattern_type="high_context_switching", confidence=0.7, description="Frequent tab switching"))

        if interaction_data.get("scroll_depth", 0) > 0.8:
            patterns.append(VisualPattern(pattern_type="deep_engagement", confidence=0.9, description="Deep content engagement"))

        if user_id not in self._patterns:
            self._patterns[user_id] = []
        self._patterns[user_id].extend(patterns)

        return {"patterns": [{"type": p.pattern_type, "confidence": p.confidence, "description": p.description} for p in patterns]}

    async def detect_learning_style(self, user_id: str) -> dict:
        patterns = self._patterns.get(user_id, [])
        if not patterns:
            return {"style": "unknown", "confidence": 0.0}

        pattern_counts = {}
        for p in patterns:
            pattern_counts[p.pattern_type] = pattern_counts.get(p.pattern_type, 0) + 1

        dominant = max(pattern_counts.items(), key=lambda x: x[1]) if pattern_counts else ("unknown", 0)
        return {"style": dominant[0], "confidence": min(0.9, dominant[1] * 0.1), "pattern_distribution": pattern_counts}

    def get_patterns(self, user_id: str) -> list[dict]:
        return [{"type": p.pattern_type, "confidence": p.confidence} for p in self._patterns.get(user_id, [])[-20:]]
