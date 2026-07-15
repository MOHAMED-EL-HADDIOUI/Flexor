"""Learning Path Engine - Generate personalized learning programs."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.models.user import User
from app.models.challenge import Challenge, ChallengeAttempt, AttemptStatus, ChallengeCategory
from app.models.cognitive_profile import (
    CognitiveProfile, CognitiveDimensionScore, CognitiveDimension,
    LearningPath,
)
from app.services.intelligence.cognitive_profile import get_or_create_profile


# Predefined learning paths
LEARNING_PATH_TEMPLATES = {
    "improve_debugging": {
        "title": "Debugging Mastery",
        "description": "Master the art of finding and fixing bugs efficiently",
        "target_dimension": CognitiveDimension.coding,
        "objectives": [
            "Identify common bug patterns",
            "Develop systematic debugging approach",
            "Improve code reading skills",
            "Build testing intuition",
        ],
        "milestones": [
            {"name": "Bug Hunter Beginner", "requirement": "Complete 5 bug fixing challenges"},
            {"name": "Pattern Recognizer", "requirement": "Score 80+ on 3 consecutive bug fixes"},
            {"name": "Debugging Expert", "requirement": "Complete a hard bug fix without hints"},
        ],
        "recommended_frequency": 3,
        "estimated_completion_days": 21,
    },
    "improve_writing": {
        "title": "Clear Writing",
        "description": "Write with clarity, structure, and impact",
        "target_dimension": CognitiveDimension.writing,
        "objectives": [
            "Structure ideas clearly",
            "Use concise language",
            "Develop professional tone",
            "Master different formats",
        ],
        "milestones": [
            {"name": "Clear Communicator", "requirement": "Score 70+ on 3 writing challenges"},
            {"name": "Pro Writer", "requirement": "Complete all writing categories"},
            {"name": "Writing Master", "requirement": "Score 90+ on a hard writing challenge"},
        ],
        "recommended_frequency": 2,
        "estimated_completion_days": 30,
    },
    "improve_interviews": {
        "title": "Interview Excellence",
        "description": "Ace behavioral and technical interviews",
        "target_dimension": CognitiveDimension.communication,
        "objectives": [
            "Structure answers with STAR method",
            "Demonstrate problem-solving process",
            "Show confidence under pressure",
            "Communicate technical concepts clearly",
        ],
        "milestones": [
            {"name": "Interview Ready", "requirement": "Complete 3 interview challenges"},
            {"name": "STAR Performer", "requirement": "Score 80+ on behavioral questions"},
            {"name": "Interview Pro", "requirement": "Complete hard interview challenges"},
        ],
        "recommended_frequency": 2,
        "estimated_completion_days": 21,
    },
    "improve_systems_thinking": {
        "title": "Systems Thinker",
        "description": "Design scalable, maintainable systems",
        "target_dimension": CognitiveDimension.systems_thinking,
        "objectives": [
            "Think at scale",
            "Consider trade-offs",
            "Design for reliability",
            "Understand distributed systems",
        ],
        "milestones": [
            {"name": "System Aware", "requirement": "Complete 3 system design challenges"},
            {"name": "Architecture Thinker", "requirement": "Score 80+ on system design"},
            {"name": "Systems Expert", "requirement": "Complete expert system design challenges"},
        ],
        "recommended_frequency": 2,
        "estimated_completion_days": 30,
    },
    "improve_decision_making": {
        "title": "Decisive Thinker",
        "description": "Make better decisions faster",
        "target_dimension": CognitiveDimension.decision_making,
        "objectives": [
            "Evaluate options systematically",
            "Consider long-term implications",
            "Manage uncertainty",
            "Learn from decisions",
        ],
        "milestones": [
            {"name": "Decisive", "requirement": "Complete 5 decision challenges"},
            {"name": "Strategic Thinker", "requirement": "Score 85+ on decision making"},
            {"name": "Decision Master", "requirement": "Complete hard decision challenges"},
        ],
        "recommended_frequency": 3,
        "estimated_completion_days": 21,
    },
}


async def get_learning_paths(db: AsyncSession, user_id: str) -> list[dict]:
    """Get all learning paths for a user."""
    result = await db.execute(
        select(LearningPath).where(
            LearningPath.user_id == user_id,
            LearningPath.is_active == True,
        )
    )
    paths = result.scalars().all()

    return [
        {
            "id": path.id,
            "title": path.title,
            "description": path.description,
            "target_dimension": path.target_dimension.value,
            "objectives": path.objectives or [],
            "milestones": path.milestones or [],
            "recommended_frequency": path.recommended_frequency,
            "estimated_completion_days": path.estimated_completion_days,
            "progress_percent": path.progress_percent,
            "created_at": path.created_at.isoformat(),
        }
        for path in paths
    ]


async def generate_recommended_paths(db: AsyncSession, user_id: str) -> list[dict]:
    """Generate recommended learning paths based on user's weaknesses."""
    profile = await get_or_create_profile(db, user_id)

    # Get dimension scores
    result = await db.execute(
        select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id)
    )
    dimensions = {d.dimension: d for d in result.scalars().all()}

    # Find weakest dimensions
    weak_dims = sorted(
        [(d.dimension, d.score) for d in dimensions.values()],
        key=lambda x: x[1]
    )[:3]

    recommendations = []
    for dim_enum, score in weak_dims:
        if score < 70:  # Only recommend if below 70
            # Find matching template
            for template_key, template in LEARNING_PATH_TEMPLATES.items():
                if template["target_dimension"] == dim_enum:
                    recommendations.append({
                        "template_key": template_key,
                        "title": template["title"],
                        "description": template["description"],
                        "target_dimension": dim_enum.value,
                        "current_score": round(score, 1),
                        "improvement_potential": round(70 - score, 1),
                        "objectives": template["objectives"],
                        "estimated_days": template["estimated_completion_days"],
                    })
                    break

    return recommendations


async def create_learning_path(db: AsyncSession, user_id: str, template_key: str) -> dict:
    """Create a new learning path from a template."""
    if template_key not in LEARNING_PATH_TEMPLATES:
        return {"error": "Invalid template key"}

    template = LEARNING_PATH_TEMPLATES[template_key]

    path = LearningPath(
        user_id=user_id,
        title=template["title"],
        description=template["description"],
        target_dimension=template["target_dimension"],
        objectives=template["objectives"],
        milestones=template["milestones"],
        recommended_frequency=template["recommended_frequency"],
        estimated_completion_days=template["estimated_completion_days"],
        progress_percent=0.0,
        is_active=True,
    )
    db.add(path)
    await db.flush()

    return {
        "id": path.id,
        "title": path.title,
        "description": path.description,
        "target_dimension": path.target_dimension.value,
        "objectives": path.objectives,
        "milestones": path.milestones,
        "recommended_frequency": path.recommended_frequency,
        "estimated_completion_days": path.estimated_completion_days,
        "progress_percent": path.progress_percent,
    }


async def update_learning_path_progress(db: AsyncSession, user_id: str, path_id: str):
    """Update progress on a learning path based on recent activity."""
    result = await db.execute(
        select(LearningPath).where(
            LearningPath.id == path_id,
            LearningPath.user_id == user_id,
        )
    )
    path = result.scalar_one_or_none()
    if not path:
        return

    # Get relevant attempts
    attempts_result = await db.execute(
        select(ChallengeAttempt)
        .where(
            ChallengeAttempt.user_id == user_id,
            ChallengeAttempt.status == AttemptStatus.evaluated,
        )
        .order_by(ChallengeAttempt.evaluated_at.desc())
        .limit(50)
    )
    attempts = attempts_result.scalars().all()

    # Calculate progress based on milestones
    completed_milestones = 0
    total_milestones = len(path.milestones or [])

    if total_milestones > 0:
        # Simple progress calculation
        relevant_attempts = [a for a in attempts if a.overall_score and a.overall_score > 0]
        completed_milestones = min(total_milestones, len(relevant_attempts) // 3)
        path.progress_percent = (completed_milestones / total_milestones) * 100

    path.updated_at = datetime.now(timezone.utc)
    await db.flush()
