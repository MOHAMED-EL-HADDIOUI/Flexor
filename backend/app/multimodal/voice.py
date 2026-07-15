"""Voice Analyzer — Voice cognitive signals analysis."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class VoiceSignal:
    signal_type: str
    value: float
    confidence: float
    timestamp: float = 0.0


class VoiceAnalyzer:
    def __init__(self):
        self._signals: dict[str, list[VoiceSignal]] = {}

    async def analyze_speech(self, user_id: str, audio_metadata: dict) -> dict:
        signals = []

        duration = audio_metadata.get("duration_seconds", 0)
        pause_count = audio_metadata.get("pause_count", 0)
        volume_variance = audio_metadata.get("volume_variance", 0)

        if duration > 0:
            speaking_rate = audio_metadata.get("word_count", 0) / (duration / 60)
            signals.append(VoiceSignal(signal_type="speaking_rate", value=speaking_rate, confidence=0.7))

        if pause_count > 5:
            signals.append(VoiceSignal(signal_type="hesitation", value=pause_count / 10, confidence=0.6))

        if volume_variance > 0.5:
            signals.append(VoiceSignal(signal_type="confidence", value=1 - volume_variance, confidence=0.5))

        if user_id not in self._signals:
            self._signals[user_id] = []
        self._signals[user_id].extend(signals)

        return {
            "signals": [{"type": s.signal_type, "value": round(s.value, 2), "confidence": s.confidence} for s in signals],
            "speaking_confidence": self._calculate_confidence(signals),
        }

    async def get_cognitive_signals(self, user_id: str) -> dict:
        signals = self._signals.get(user_id, [])
        if not signals:
            return {"confidence": 0.5, "engagement": 0.5}

        confidence_signals = [s for s in signals if s.signal_type == "confidence"]
        avg_confidence = sum(s.value for s in confidence_signals) / len(confidence_signals) if confidence_signals else 0.5

        return {"confidence": round(avg_confidence, 2), "engagement": round(min(1.0, len(signals) * 0.1), 2)}

    def _calculate_confidence(self, signals: list[VoiceSignal]) -> float:
        if not signals:
            return 0.5
        return round(sum(s.confidence for s in signals) / len(signals), 2)
