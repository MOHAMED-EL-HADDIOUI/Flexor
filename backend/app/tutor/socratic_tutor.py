"""Socratic Tutor — Ask adaptive questions, detect misconceptions, guide reasoning."""
from dataclasses import dataclass, field
from typing import Any


@dataclass
class TutorInteraction:
    question: str
    expected_reasoning: str
    misconception_detected: str | None = None
    follow_up: str = ""


class SocraticTutor:
    def __init__(self):
        self._interaction_history: list[dict] = []
        self._misconceptions: dict[str, list[str]] = {}

    async def generate_question(self, user_id: str, context: dict) -> dict:
        topic = context.get("topic", "general")
        difficulty = context.get("difficulty", "medium")
        recent_errors = context.get("recent_errors", [])

        question_templates = {
            "easy": [
                "What do you think about {topic}?",
                "Can you explain {topic} in your own words?",
                "What assumptions are you making about {topic}?",
            ],
            "medium": [
                "How would you approach solving {topic}?",
                "What evidence supports your reasoning about {topic}?",
                "What alternatives have you considered for {topic}?",
            ],
            "hard": [
                "What are the trade-offs in your approach to {topic}?",
                "How would you verify your solution for {topic}?",
                "What would happen if your assumption about {topic} was wrong?",
            ],
        }

        templates = question_templates.get(difficulty, question_templates["medium"])
        question = templates[len(self._interaction_history) % len(templates)].format(topic=topic)

        misconception = None
        if recent_errors:
            misconception = self._detect_misconception(recent_errors)

        interaction = {
            "user_id": user_id,
            "question": question,
            "topic": topic,
            "difficulty": difficulty,
            "misconception": misconception,
        }
        self._interaction_history.append(interaction)

        return {"question": question, "topic": topic, "misconception": misconception}

    async def evaluate_response(self, user_id: str, response: str, context: dict) -> dict:
        reasoning_quality = self._assess_reasoning(response)
        misconceptions = self._check_misconceptions(response)

        if misconceptions:
            if user_id not in self._misconceptions:
                self._misconceptions[user_id] = []
            self._misconceptions[user_id].extend(misconceptions)

        return {
            "reasoning_quality": reasoning_quality,
            "misconceptions": misconceptions,
            "feedback": self._generate_feedback(reasoning_quality, misconceptions),
            "next_question": await self._generate_follow_up(user_id, response, context),
        }

    def _detect_misconception(self, errors: list[str]) -> str | None:
        common_misconceptions = {
            "recursion": "May not understand base cases",
            "iteration": "May confuse for/while loop behavior",
            "scope": "May not understand variable scope",
        }
        for error in errors:
            for keyword, misconception in common_misconceptions.items():
                if keyword in error.lower():
                    return misconception
        return None

    def _assess_reasoning(self, response: str) -> float:
        reasoning_markers = ["because", "therefore", "first", "second", "however", "alternatively"]
        count = sum(1 for marker in reasoning_markers if marker in response.lower())
        return min(1.0, count * 0.2 + 0.3)

    def _check_misconceptions(self, response: str) -> list[str]:
        misconceptions = []
        if "always" in response.lower() and "never" in response.lower():
            misconceptions.append("Absolute thinking detected")
        if len(response.split()) < 10:
            misconceptions.append("Response too brief - may indicate uncertainty")
        return misconceptions

    def _generate_feedback(self, quality: float, misconceptions: list[str]) -> str:
        if misconceptions:
            return f"I notice some misconceptions: {', '.join(misconceptions)}. Let's explore this further."
        elif quality > 0.7:
            return "Excellent reasoning! You're on the right track."
        elif quality > 0.4:
            return "Good thinking. Can you elaborate on your reasoning?"
        else:
            return "Let's break this down step by step."

    async def _generate_follow_up(self, user_id: str, response: str, context: dict) -> str:
        return "Can you explain your reasoning in more detail?"
