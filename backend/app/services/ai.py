"""AI Coach service using NVIDIA NIM (OpenAI-compatible API)."""
import json
import httpx
from app.core.config import get_settings

settings = get_settings()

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

Response format — you MUST respond with valid JSON in this exact structure:
{
  "response": "Your main coaching response (2-3 sentences, Socratic style)",
  "hints": ["hint 1 (optional, max 2)", "hint 2 (optional, max 2)"],
  "follow_up_questions": ["question 1", "question 2"]
}

Keep responses concise. Maximum 3 sentences for the main response. Maximum 2 hints. Maximum 2 follow-up questions.
Always respond in the same language as the user's message."""


def _build_fallback_response(message: str) -> dict:
    """Keyword-based fallback when API is unavailable."""
    msg = message.lower()
    if any(w in msg for w in ["stuck", "help", "don't know", "confused"]):
        return {
            "response": "I won't give you the answer, but let me ask: what assumptions are you making about this problem? Have you tried breaking it down into smaller pieces?",
            "hints": ["Try writing down what you know vs what you need to find", "Consider if there's a simpler version of this problem you could solve first"],
            "follow_up_questions": ["What would happen if you approached this from the opposite direction?", "Can you explain the problem to me as if I were a beginner?"],
        }
    elif any(w in msg for w in ["decision", "choose", "option", "which"]):
        return {
            "response": "Interesting. What are the key factors you're weighing? What would happen if you chose the opposite of your current leaning?",
            "hints": ["List the pros and cons explicitly", "Consider the long-term implications of each option"],
            "follow_up_questions": ["What's the worst that could happen with each choice?", "Who else is affected by this decision?"],
        }
    elif any(w in msg for w in ["writing", "essay", "email", "content"]):
        return {
            "response": "Great goal! Before we start, what's the one thing you want your reader to remember after reading your piece?",
            "hints": ["Start with your main point, then support it", "Read it aloud to catch awkward phrasing"],
            "follow_up_questions": ["Who is your audience and what do they care about?", "What action do you want the reader to take?"],
        }
    elif any(w in msg for w in ["critical", "think", "analyze", "argument"]):
        return {
            "response": "Critical thinking starts with questioning assumptions. What's something everyone accepts as true that you think deserves more scrutiny?",
            "hints": ["Look for hidden assumptions in the argument", "Consider alternative explanations"],
            "follow_up_questions": ["What evidence would change your mind?", "Are there any logical fallacies in this reasoning?"],
        }
    elif any(w in msg for w in ["code", "bug", "function", "programming"]):
        return {
            "response": "Before looking at the code, can you describe what the function should do in plain English? What are the inputs and expected outputs?",
            "hints": ["Start with a simple test case you can trace through by hand", "Consider edge cases early"],
            "follow_up_questions": ["What would happen with empty or null inputs?", "Can you think of a smaller version of this problem?"],
        }
    else:
        return {
            "response": "That's a great topic. Let me ask you this: what do you already know about it, and where do you feel uncertain? Sometimes mapping your knowledge gaps is the first step.",
            "hints": ["Write down what you know for certain", "Identify the specific area where you're stuck"],
            "follow_up_questions": ["What resources have you already tried?", "Can you explain your current approach to me?"],
        }


async def chat_with_coach(message: str, conversation_history: list[dict] | None = None) -> dict:
    """
    Send a message to the AI Coach via NVIDIA NIM API (OpenAI-compatible).

    Falls back to keyword-based responses if the API is unavailable.
    """
    if not settings.NVIDIA_API_KEY:
        return _build_fallback_response(message)

    messages = [{"role": "system", "content": COACH_SYSTEM_PROMPT}]

    if conversation_history:
        for msg in conversation_history[-10:]:
            messages.append({"role": msg["role"], "content": msg["content"]})

    messages.append({"role": "user", "content": message})

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                f"{settings.NVIDIA_API_BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {settings.NVIDIA_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": settings.NVIDIA_MODEL,
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 512,
                    "top_p": 0.9,
                },
            )

            if response.status_code != 200:
                return _build_fallback_response(message)

            data = response.json()
            content = data["choices"][0]["message"]["content"]

            # Try to parse as JSON
            try:
                # Handle markdown code blocks
                if "```json" in content:
                    content = content.split("```json")[1].split("```")[0].strip()
                elif "```" in content:
                    content = content.split("```")[1].split("```")[0].strip()
                result = json.loads(content)
                # Validate structure
                if "response" not in result:
                    raise ValueError("Missing 'response' field")
                return {
                    "response": result["response"],
                    "hints": result.get("hints", [])[:2],
                    "follow_up_questions": result.get("follow_up_questions", [])[:2],
                }
            except (json.JSONDecodeError, ValueError, IndexError):
                # If JSON parsing fails, use the raw text as response
                return {
                    "response": content[:500],
                    "hints": [],
                    "follow_up_questions": [],
                }

    except (httpx.TimeoutException, httpx.RequestError, Exception):
        return _build_fallback_response(message)
