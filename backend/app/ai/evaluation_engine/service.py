"""AI-powered Evaluation Engine with provider abstraction and fallback."""
import json
from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.evaluation_engine.provider import get_provider, LocalProvider
from app.services.evaluation import evaluate_answer as algo_evaluate


async def evaluate_answer_ai(db: AsyncSession, answer: str, challenge, time_taken: int, time_limit: int, user_context: dict | None = None) -> dict:
    """Evaluate answer using AI provider with algorithmic fallback."""
    provider = get_provider()

    if isinstance(provider, LocalProvider):
        return algo_evaluate(answer, challenge, time_taken, time_limit)

    try:
        result = await provider.evaluate(
            answer=answer,
            challenge_prompt=challenge.prompt,
            sample_solution=challenge.sample_solution,
            context={"time_taken": time_taken, "time_limit": time_limit, **(user_context or {})},
        )
        return _normalize_ai_result(result, time_taken, time_limit)
    except Exception:
        return algo_evaluate(answer, challenge, time_taken, time_limit)


def _normalize_ai_result(result: dict, time_taken: int, time_limit: int) -> dict:
    accuracy = max(0, min(100, result.get("accuracy_score", 50)))
    reasoning = max(0, min(100, result.get("reasoning_quality", 50)))
    creativity = max(0, min(100, result.get("creativity", 50)))
    clarity = max(0, min(100, result.get("clarity", 50)))
    independence = max(0, min(100, result.get("independence", 50)))
    overall = result.get("overall_score") or (accuracy * 0.3 + reasoning * 0.25 + creativity * 0.15 + clarity * 0.15 + independence * 0.15)

    efficiency = min(1.0, time_limit / max(time_taken, 1))
    speed_score = 100 if efficiency >= 0.75 else 85 if efficiency >= 0.5 else 65 if efficiency >= 0.25 else 40

    return {
        "accuracy_score": round(accuracy, 1),
        "reasoning_score": round(reasoning, 1),
        "originality_score": round(creativity, 1),
        "speed_score": speed_score,
        "confidence_score": round(independence, 1),
        "overall_score": round(overall, 1),
        "feedback": result.get("feedback", "Evaluation complete."),
        "improvements": result.get("improvements", []),
        "breakdown": {
            "time_taken": time_taken,
            "time_limit": time_limit,
            "efficiency": round(efficiency, 2),
            "ai_powered": True,
        },
    }
