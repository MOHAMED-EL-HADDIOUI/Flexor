"""Pair Programming Assistant — Real-time assistance, context-aware suggestions, debugging."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class PairProgrammingAssistant:
    def __init__(self):
        self._sessions: dict[str, list[dict]] = {}
        self._suggestions: list[dict] = []

    async def get_suggestion(self, context: dict) -> dict:
        code = context.get("code", "")
        language = context.get("language", "python")

        suggestions = []
        if len(code.split('\n')) > 50:
            suggestions.append({"type": "refactor", "description": "Consider breaking this into smaller functions"})
        if 'TODO' in code or 'FIXME' in code:
            suggestions.append({"type": "todo", "description": "Unresolved TODO/FIXME found"})

        return {"suggestions": suggestions, "language": language, "timestamp": datetime.now(timezone.utc).isoformat()}

    async def debug_assistance(self, error: str, context: dict) -> dict:
        suggestions = []
        if "TypeError" in error:
            suggestions.append({"type": "type_error", "description": "Check variable types and conversions"})
        elif "KeyError" in error:
            suggestions.append({"type": "key_error", "description": "Verify dictionary key existence"})
        elif "IndexError" in error:
            suggestions.append({"type": "index_error", "description": "Check array bounds"})

        return {"error": error, "suggestions": suggestions, "confidence": 0.7}

    async def explain_code(self, code: str, language: str) -> dict:
        lines = code.split('\n')
        return {
            "language": language,
            "line_count": len(lines),
            "complexity": "low" if len(lines) < 50 else "medium" if len(lines) < 200 else "high",
            "explanation": f"Code contains {len(lines)} lines in {language}",
        }

    def get_sessions(self, user_id: str) -> list[dict]:
        return self._sessions.get(user_id, [])[-10:]
