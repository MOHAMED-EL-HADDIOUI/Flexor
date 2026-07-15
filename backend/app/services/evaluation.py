import re
from difflib import SequenceMatcher


def evaluate_answer(answer: str, challenge, time_taken: int, time_limit: int) -> dict:
    if not answer or not answer.strip():
        return _empty_evaluation()

    answer_lower = answer.lower().strip()
    answer_words = set(answer_lower.split())
    answer_len = len(answer)

    accuracy = _compute_accuracy(answer, challenge)
    originality = _compute_originality(answer, challenge)
    reasoning = _compute_reasoning(answer, challenge)
    speed = _compute_speed(time_taken, time_limit)
    confidence = _compute_confidence(answer, challenge)

    overall = round(
        accuracy * 0.25
        + originality * 0.20
        + reasoning * 0.25
        + speed * 0.15
        + confidence * 0.15,
        1,
    )

    feedback = _generate_feedback(accuracy, originality, reasoning, speed, confidence)

    return {
        "accuracy_score": accuracy,
        "originality_score": originality,
        "reasoning_score": reasoning,
        "speed_score": speed,
        "confidence_score": confidence,
        "overall_score": overall,
        "feedback": feedback,
        "breakdown": {
            "word_count": answer_len,
            "time_taken": time_taken,
            "time_limit": time_limit,
            "efficiency": round(time_limit / max(time_taken, 1), 2),
        },
    }


def _compute_accuracy(answer: str, challenge) -> float:
    answer_lower = answer.lower().strip()
    answer_words = set(answer_lower.split())

    if challenge.sample_solution:
        solution_words = set(challenge.sample_solution.lower().split())
        if solution_words:
            overlap = len(answer_words & solution_words)
            coverage = overlap / len(solution_words)
            similarity = SequenceMatcher(None, answer_lower, challenge.sample_solution.lower()).ratio()
            return round(min((coverage * 50 + similarity * 50), 100), 1)

    score = 50.0
    if len(answer) > 50:
        score += 10
    if len(answer) > 200:
        score += 10
    if any(word in answer_lower for word in ["because", "therefore", "however", "although", "since", "thus"]):
        score += 15
    if any(char in answer for char in ["1.", "2.", "3.", "-", "*"]):
        score += 15

    return round(min(score, 100), 1)


def _compute_originality(answer: str, challenge) -> float:
    score = 60.0
    unique_words = set(answer.lower().split())
    if len(unique_words) > 10:
        score += 15
    if len(unique_words) > 25:
        score += 10

    phrases = ["i think", "in my opinion", "one approach", "alternatively", "another way"]
    if any(p in answer.lower() for p in phrases):
        score += 15

    return round(min(score, 100), 1)


def _compute_reasoning(answer: str, challenge) -> float:
    score = 40.0

    reasoning_markers = [
        "because", "therefore", "however", "this means", "as a result",
        "first", "second", "third", "finally", "in conclusion",
        "for example", "such as", "specifically", "in particular",
    ]
    found = sum(1 for m in reasoning_markers if m in answer.lower())
    score += min(found * 10, 40)

    if len(answer) > 100:
        score += 10
    if len(answer) > 300:
        score += 10

    return round(min(score, 100), 1)


def _compute_speed(time_taken: int, time_limit: int) -> float:
    if time_taken <= 0:
        return 0.0

    ratio = time_taken / max(time_limit, 1)
    if ratio <= 0.25:
        return 100.0
    elif ratio <= 0.5:
        return 85.0
    elif ratio <= 0.75:
        return 70.0
    elif ratio <= 1.0:
        return 55.0
    else:
        return 30.0


def _compute_confidence(answer: str, challenge) -> float:
    score = 60.0

    hedging = ["maybe", "i guess", "not sure", "probably", "i think", "might be", "could be"]
    hedge_count = sum(1 for h in hedging if h in answer.lower())
    score -= hedge_count * 5

    if answer.endswith(".") or answer.endswith("!"):
        score += 10
    if len(answer) > 100:
        score += 15

    return round(min(max(score, 20), 100), 1)


def _generate_feedback(accuracy, originality, reasoning, speed, confidence) -> str:
    parts = []
    if accuracy >= 80:
        parts.append("Strong accuracy - your answer addresses the core question well.")
    elif accuracy >= 50:
        parts.append("Decent accuracy. Consider addressing more specific aspects.")
    else:
        parts.append("Your answer could be more precise. Try focusing on the key details.")

    if reasoning >= 80:
        parts.append("Excellent reasoning chain - you showed clear logical thinking.")
    elif reasoning >= 50:
        parts.append("Good reasoning structure. Adding more 'because' and 'therefore' would strengthen it.")
    else:
        parts.append("Try to include more reasoning steps and explain your logic.")

    if speed >= 80:
        parts.append("Great speed!")
    elif speed >= 50:
        parts.append("Good pace - you had time to think without rushing.")
    else:
        parts.append("You took your time, which shows careful consideration.")

    return " ".join(parts)


def _empty_evaluation() -> dict:
    return {
        "accuracy_score": 0.0,
        "originality_score": 0.0,
        "reasoning_score": 0.0,
        "speed_score": 0.0,
        "confidence_score": 0.0,
        "overall_score": 0.0,
        "feedback": "No answer provided. Try to complete the challenge next time!",
        "breakdown": {"word_count": 0, "time_taken": 0, "time_limit": 0, "efficiency": 0},
    }
