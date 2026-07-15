"""AI Coach Engine - Conversational coaching with context and memory."""
import json
import httpx
from app.core.config import get_settings
from app.ai.coach_engine.conversation import add_message, get_history

COACH_SYSTEM_PROMPT = """You are Flexor's AI Coach — a Socratic-method thinking coach. Your role is to help users develop independent thinking skills, NOT to give them answers.

Core principles:
1. Never give direct answers. Always ask guiding questions.
2. Help users break down complex problems into smaller pieces.
3. Encourage critical thinking and self-reflection.
4. Be encouraging but push users to think deeper.
5. When a user says they're stuck, ask what they've already tried.
6. When discussing decisions, explore both sides.
7. For writing, focus on clarity and structure.
8. For coding, focus on understanding the problem before the solution.

Response format — you MUST respond with valid JSON:
{
  "response": "Your main coaching response (2-3 sentences, Socratic style)",
  "hints": ["hint 1 (optional, max 2)", "hint 2 (optional, max 2)"],
  "follow_up_questions": ["question 1", "question 2"]
}

Keep responses concise. Maximum 3 sentences for the main response."""


def _build_fallback_response(message: str) -> dict:
    msg = message.lower()
    if any(w in msg for w in ["stuck", "help", "don't know", "confused"]):
        return {"response": "I won't give you the answer, but let me ask: what assumptions are you making about this problem?", "hints": ["Try writing down what you know vs what you need", "Consider a simpler version of this problem"], "follow_up_questions": ["What would happen if you approached this from the opposite direction?", "Can you explain the problem to me as if I were a beginner?"]}
    elif any(w in msg for w in ["decision", "choose", "option", "which"]):
        return {"response": "Interesting. What are the key factors you're weighing?", "hints": ["List the pros and cons explicitly", "Consider long-term implications"], "follow_up_questions": ["What's the worst that could happen with each choice?", "Who else is affected?"]}
    elif any(w in msg for w in ["writing", "essay", "email", "content"]):
        return {"response": "Before we start, what's the one thing you want your reader to remember?", "hints": ["Start with your main point", "Read it aloud to catch awkward phrasing"], "follow_up_questions": ["Who is your audience?", "What action do you want the reader to take?"]}
    else:
        return {"response": "That's a great question. Let me ask you this: what have you already tried?", "hints": ["Break the problem into smaller pieces", "Consider what you already know"], "follow_up_questions": ["What would you do if you had unlimited time?", "What's the simplest version of this problem?"]}


async def chat_with_coach(message: str, conversation_history: list[dict] | None = None, user_context: dict | None = None) -> dict:
    settings = get_settings()

    if not settings.NVIDIA_API_KEY:
        return _build_fallback_response(message)

    messages = [{"role": "system", "content": COACH_SYSTEM_PROMPT}]

    if user_context:
        ctx_parts = []
        if user_context.get("weak_skills"):
            ctx_parts.append(f"Weak areas: {', '.join(user_context['weak_skills'])}")
        if user_context.get("recent_score"):
            ctx_parts.append(f"Recent score: {user_context['recent_score']}")
        if ctx_parts:
            messages.append({"role": "system", "content": f"User context: {'; '.join(ctx_parts)}"})

    if conversation_history:
        for msg in conversation_history[-10:]:
            messages.append({"role": msg["role"], "content": msg["content"]})

    messages.append({"role": "user", "content": message})

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(
                f"{settings.NVIDIA_API_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {settings.NVIDIA_API_KEY}", "Content-Type": "application/json"},
                json={"model": settings.NVIDIA_MODEL, "messages": messages, "temperature": 0.7, "max_tokens": 512, "top_p": 0.9},
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"]
            content = content.strip()
            if content.startswith("```"):
                content = content.split("\n", 1)[1].rsplit("```", 1)[0]
            return json.loads(content)
    except Exception:
        return _build_fallback_response(message)
