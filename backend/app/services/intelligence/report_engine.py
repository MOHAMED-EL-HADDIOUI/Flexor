"""Report Engine - Generate personalized weekly and monthly reports."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus, ChallengeCategory
from app.models.cognitive_profile import CognitiveDimensionScore
from app.services.intelligence.cognitive_profile import get_or_create_profile
from app.services.intelligence.fitness_model import calculate_fitness_score
from app.services.intelligence.skill_decay import detect_skill_decay
from app.services.intelligence.prediction_engine import get_all_predictions


async def generate_weekly_report(db: AsyncSession, user_id: str) -> dict:
    """Generate a personalized weekly report."""
    now = datetime.now(timezone.utc)
    week_start = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
    week_end = week_start + timedelta(days=7)
    prev_week_start = week_start - timedelta(days=7)

    # Get this week's attempts
    this_week_result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= week_start,
            ChallengeAttempt.evaluated_at < week_end,
        )
    )
    this_week = this_week_result.scalars().all()

    # Get last week's attempts
    prev_week_result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= prev_week_start,
            ChallengeAttempt.evaluated_at < week_start,
        )
    )
    prev_week = prev_week_result.scalars().all()

    # Calculate metrics
    this_week_scores = [a.overall_score for a in this_week if a.overall_score]
    prev_week_scores = [a.overall_score for a in prev_week if a.overall_score]

    avg_score = sum(this_week_scores) / len(this_week_scores) if this_week_scores else 0
    prev_avg = sum(prev_week_scores) / len(prev_week_scores) if prev_week_scores else avg_score

    independent = [a for a in this_week if not a.used_ai_hint]
    independence_rate = (len(independent) / max(len(this_week), 1)) * 100

    # Get best performance
    best_attempt = max(this_week, key=lambda a: a.overall_score or 0) if this_week else None

    # Get skill scores
    category_scores = {}
    for a in this_week:
        if a.overall_score:
            ch_result = await db.execute(select(Challenge).where(Challenge.id == a.challenge_id))
            ch = ch_result.scalar_one_or_none()
            if ch:
                cat = ch.category.value
                if cat not in category_scores:
                    category_scores[cat] = []
                category_scores[cat].append(a.overall_score)

    skill_avg = {cat: sum(scores)/len(scores) for cat, scores in category_scores.items()}

    # Find most improved and declining
    most_improved = _find_most_improved(skill_avg, prev_week_scores, this_week_scores)
    declining = _find_declining(skill_avg)

    # Generate recommendations
    recommendations = _generate_weekly_recommendations(
        avg_score, independence_rate, skill_avg, len(this_week)
    )

    # Goals for next week
    goals = _generate_weekly_goals(avg_score, skill_avg, independence_rate)

    return {
        "period": {
            "start": week_start.date().isoformat(),
            "end": (week_end - timedelta(days=1)).date().isoformat(),
        },
        "summary": {
            "challenges_completed": len(this_week),
            "average_score": round(avg_score, 1),
            "score_change": round(avg_score - prev_avg, 1),
            "independence_rate": round(independence_rate, 1),
            "best_score": round(best_attempt.overall_score, 1) if best_attempt else 0,
        },
        "skill_scores": {k: round(v, 1) for k, v in skill_avg.items()},
        "most_improved": most_improved,
        "declining_areas": declining,
        "recommendations": recommendations,
        "goals": goals,
        "highlights": _generate_highlights(this_week, best_attempt),
    }


async def generate_monthly_report(db: AsyncSession, user_id: str) -> dict:
    """Generate an executive-level monthly report."""
    now = datetime.now(timezone.utc)
    month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    prev_month_start = (month_start - timedelta(days=1)).replace(day=1)

    # Get this month's attempts
    this_month_result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= month_start,
        )
    )
    this_month = this_month_result.scalars().all()

    # Get last month's attempts
    prev_month_result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
            ChallengeAttempt.evaluated_at >= prev_month_start,
            ChallengeAttempt.evaluated_at < month_start,
        )
    )
    prev_month = prev_month_result.scalars().all()

    # Calculate metrics
    this_scores = [a.overall_score for a in this_month if a.overall_score]
    prev_scores = [a.overall_score for a in prev_month if a.overall_score]

    avg_score = sum(this_scores) / len(this_scores) if this_scores else 0
    prev_avg = sum(prev_scores) / len(prev_scores) if prev_scores else avg_score

    # Get cognitive profile
    profile_data = await calculate_fitness_score(db, user_id, "monthly")

    # Get skill decay
    decay_items = await detect_skill_decay(db, user_id)

    # Get predictions
    predictions = await get_all_predictions(db, user_id)

    # Generate insights
    insights = _generate_monthly_insights(
        len(this_month), avg_score, prev_avg, profile_data, decay_items
    )

    # Generate roadmap
    roadmap = _generate_learning_roadmap(profile_data, decay_items)

    return {
        "period": {
            "month": now.strftime("%B %Y"),
            "start": month_start.date().isoformat(),
        },
        "executive_summary": {
            "total_challenges": len(this_month),
            "average_score": round(avg_score, 1),
            "score_change": round(avg_score - prev_avg, 1),
            "cognitive_fitness": round(profile_data["overall_score"], 1),
            "active_days": len(set(a.evaluated_at.date() for a in this_month if a.evaluated_at)),
        },
        "skill_evolution": profile_data.get("skill_scores", {}),
        "strengths": _identify_strengths(profile_data),
        "weaknesses": _identify_weaknesses(profile_data, decay_items),
        "predictions": predictions,
        "insights": insights,
        "roadmap": roadmap,
        "recommendations": _generate_monthly_recommendations(profile_data, decay_items),
    }


def _find_most_improved(skill_avg: dict, prev_scores: list, curr_scores: list) -> str:
    """Find the most improved skill area."""
    if not skill_avg:
        return "No data yet"

    # Simple heuristic: category with highest score
    best = max(skill_avg.items(), key=lambda x: x[1])
    return best[0].replace("_", " ").title()


def _find_declining(skill_avg: dict) -> list[str]:
    """Find declining skill areas."""
    declining = []
    for cat, score in skill_avg.items():
        if score < 50:
            declining.append(cat.replace("_", " ").title())
    return declining[:3]


def _generate_weekly_recommendations(avg_score: float, independence_rate: float, skill_avg: dict, challenge_count: int) -> list[str]:
    """Generate personalized recommendations."""
    recs = []

    if challenge_count < 5:
        recs.append("Try to complete at least 5 challenges this week for steady improvement.")

    if independence_rate < 50:
        recs.append("Work on completing challenges without AI hints to build independence.")

    if avg_score < 60:
        recs.append("Focus on understanding the problem before answering. Take your time.")

    weak_skills = [cat for cat, score in skill_avg.items() if score < 50]
    if weak_skills:
        recs.append(f"Practice {weak_skills[0].replace('_', ' ')} to strengthen weak areas.")

    if avg_score > 80:
        recs.append("Great performance! Try harder challenges to keep growing.")

    return recs[:4]


def _generate_weekly_goals(avg_score: float, skill_avg: dict, independence_rate: float) -> list[dict]:
    """Generate goals for next week."""
    goals = []

    goals.append({
        "title": "Complete 5+ challenges",
        "description": "Consistent practice drives improvement",
        "target": 5,
        "current": 0,
    })

    if independence_rate < 70:
        goals.append({
            "title": "Increase independence",
            "description": "Try to solve challenges without AI hints",
            "target": 70,
            "current": round(independence_rate),
        })

    weak = [cat for cat, score in skill_avg.items() if score < 60]
    if weak:
        goals.append({
            "title": f"Improve {weak[0].replace('_', ' ')}",
            "description": "Focus practice on this weak area",
            "target": 70,
            "current": round(skill_avg.get(weak[0], 0)),
        })

    return goals


def _generate_highlights(attempts: list, best_attempt) -> list[str]:
    """Generate highlights from the week."""
    highlights = []

    if best_attempt:
        highlights.append(f"Achieved a score of {best_attempt.overall_score:.0f} on a challenge!")

    independent = [a for a in attempts if not a.used_ai_hint]
    if len(independent) > 3:
        highlights.append(f"Completed {len(independent)} challenges independently!")

    if len(attempts) > 7:
        highlights.append("Maintained consistent daily practice!")

    return highlights[:3]


def _generate_monthly_insights(challenge_count: int, avg_score: float, prev_avg: float, profile_data: dict, decay_items: list) -> list[str]:
    """Generate insights for monthly report."""
    insights = []

    if avg_score > prev_avg + 5:
        insights.append(f"Strong improvement! Average score increased by {avg_score - prev_avg:.1f} points.")
    elif avg_score < prev_avg - 5:
        insights.append(f"Scores declined by {prev_avg - avg_score:.1f} points. Focus on consistency.")

    weak_decay = [d for d in decay_items if d["priority"] >= 3]
    if weak_decay:
        insights.append(f"{len(weak_decay)} skills need attention to prevent further decay.")

    if challenge_count > 30:
        insights.append("Excellent engagement! You're in the top tier of active users.")

    return insights[:5]


def _identify_strengths(profile_data: dict) -> list[str]:
    """Identify cognitive strengths."""
    skills = profile_data.get("skill_scores", {})
    strengths = [cat.replace("_", " ").title() for cat, score in skills.items() if score >= 75]
    return strengths[:3]


def _identify_weaknesses(profile_data: dict, decay_items: list) -> list[str]:
    """Identify cognitive weaknesses."""
    skills = profile_data.get("skill_scores", {})
    weak = [cat.replace("_", " ").title() for cat, score in skills.items() if score < 50]

    decay_weak = [d["dimension"].replace("_", " ").title() for d in decay_items if d["priority"] >= 4]

    return list(set(weak + decay_weak))[:3]


def _generate_learning_roadmap(profile_data: dict, decay_items: list) -> list[dict]:
    """Generate a learning roadmap."""
    roadmap = []

    # Prioritize by decay
    for item in decay_items[:3]:
        if item["priority"] >= 3:
            roadmap.append({
                "dimension": item["dimension"].replace("_", " ").title(),
                "action": f"Practice {item['dimension'].replace('_', ' ')} challenges",
                "frequency": "3x per week",
                "priority": "high" if item["priority"] >= 4 else "medium",
            })

    return roadmap


def _generate_monthly_recommendations(profile_data: dict, decay_items: list) -> list[str]:
    """Generate monthly recommendations."""
    recs = []

    if profile_data["overall_score"] < 60:
        recs.append("Focus on building foundational skills through easier challenges.")

    high_decay = [d for d in decay_items if d["priority"] >= 4]
    if high_decay:
        recs.append(f"Priority: Review {high_decay[0]['dimension'].replace('_', ' ')} to prevent skill loss.")

    return recs[:4]
