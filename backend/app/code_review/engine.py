"""Code Review Engine — Review PRs, detect bugs, performance, security, standards."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


class CodeReviewEngine:
    def __init__(self):
        self._reviews: list[dict] = []

    async def review_code(self, code: str, context: dict | None = None) -> dict:
        issues = []
        if len(code.split('\n')) > 500:
            issues.append({"type": "complexity", "severity": "medium", "description": "File too long — consider splitting"})
        if 'eval(' in code or 'exec(' in code:
            issues.append({"type": "security", "severity": "critical", "description": "Dynamic code execution detected"})
        if 'password' in code.lower() and '=' in code:
            issues.append({"type": "security", "severity": "high", "description": "Potential hardcoded credentials"})

        self._reviews.append({"issues": len(issues), "timestamp": datetime.now(timezone.utc).isoformat()})
        return {"issues": issues, "score": max(0, 100 - len(issues) * 10), "recommendation": "Approved" if len(issues) == 0 else "Changes requested"}

    async def analyze_performance(self, code: str) -> dict:
        issues = []
        if 'for' in code and 'in' in code:
            nested = code.count('for') * code.count('in')
            if nested > 3:
                issues.append({"type": "performance", "description": "Deeply nested loops detected"})
        return {"issues": issues, "optimization_score": max(0, 100 - len(issues) * 15)}

    async def check_security(self, code: str) -> dict:
        issues = []
        dangerous = ['eval(', 'exec(', 'os.system(', 'subprocess.call(']
        for pattern in dangerous:
            if pattern in code:
                issues.append({"type": "security", "severity": "critical", "pattern": pattern})
        return {"issues": issues, "secure": len(issues) == 0}

    async def check_standards(self, code: str) -> dict:
        issues = []
        lines = code.split('\n')
        long_lines = [i for i, line in enumerate(lines) if len(line) > 120]
        if long_lines:
            issues.append({"type": "style", "description": f"{len(long_lines)} lines exceed 120 characters"})
        return {"issues": issues, "compliant": len(issues) == 0}

    def get_reviews(self) -> list[dict]:
        return self._reviews[-20:]
