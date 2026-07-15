"""Multi-provider abstraction for AI-powered evaluation."""
import json
import httpx
from abc import ABC, abstractmethod
from app.core.config import get_settings


class AIProvider(ABC):
    @abstractmethod
    async def evaluate(self, answer: str, challenge_prompt: str, sample_solution: str | None, context: dict) -> dict:
        pass


class NVIDIAProvider(AIProvider):
    async def evaluate(self, answer, challenge_prompt, sample_solution, context):
        settings = get_settings()
        system_prompt = _build_evaluation_prompt()
        user_msg = f"Challenge: {challenge_prompt}\n\nUser Answer: {answer}"
        if sample_solution:
            user_msg += f"\n\nReference Solution: {sample_solution}"

        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                f"{settings.NVIDIA_API_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {settings.NVIDIA_API_KEY}", "Content-Type": "application/json"},
                json={"model": settings.NVIDIA_MODEL, "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_msg}], "temperature": 0.3, "max_tokens": 1024},
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"]
            content = content.strip()
            if content.startswith("```"):
                content = content.split("\n", 1)[1].rsplit("```", 1)[0]
            return json.loads(content)


class OpenAIProvider(AIProvider):
    async def evaluate(self, answer, challenge_prompt, sample_solution, context):
        settings = get_settings()
        api_key = getattr(settings, "OPENAI_API_KEY", None)
        if not api_key:
            raise ValueError("OPENAI_API_KEY not configured")
        system_prompt = _build_evaluation_prompt()
        user_msg = f"Challenge: {challenge_prompt}\n\nUser Answer: {answer}"
        if sample_solution:
            user_msg += f"\n\nReference Solution: {sample_solution}"

        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                json={"model": "gpt-4o-mini", "messages": [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_msg}], "temperature": 0.3, "max_tokens": 1024},
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"]
            content = content.strip()
            if content.startswith("```"):
                content = content.split("\n", 1)[1].rsplit("```", 1)[0]
            return json.loads(content)


class LocalProvider(AIProvider):
    async def evaluate(self, answer, challenge_prompt, sample_solution, context):
        from app.services.evaluation import evaluate_answer as algo_evaluate
        return algo_evaluate(answer, type('Challenge', (), {'sample_solution': sample_solution, 'prompt': challenge_prompt})(), context.get("time_taken", 300), context.get("time_limit", 300))


def _build_evaluation_prompt():
    return """You are an expert evaluator for cognitive challenges. Evaluate the user's answer and return a JSON response with these fields:
{
  "accuracy_score": <0-100>,
  "reasoning_quality": <0-100>,
  "creativity": <0-100>,
  "clarity": <0-100>,
  "independence": <0-100>,
  "overall_score": <0-100 weighted average>,
  "feedback": "<2-3 sentences of constructive feedback>",
  "improvements": ["<specific improvement suggestion 1>", "<specific improvement suggestion 2>"]
}
Be fair and constructive. Return ONLY valid JSON, no markdown fences."""


def get_provider() -> AIProvider:
    settings = get_settings()
    if settings.NVIDIA_API_KEY:
        return NVIDIAProvider()
    return LocalProvider()
