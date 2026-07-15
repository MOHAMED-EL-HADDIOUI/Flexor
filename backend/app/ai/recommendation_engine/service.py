"""Learning Path Engine - Generate personalized learning programs."""
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.challenge import ChallengeAttempt, AttemptStatus
from app.models.cognitive_profile import CognitiveDimensionScore, CognitiveDimension, LearningPath
from app.ai.cognitive_profile.service import get_or_create_profile


LEARNING_PATH_TEMPLATES = {
    "improve_debugging": {"title": "Debugging Mastery", "description": "Master finding and fixing bugs", "target_dimension": CognitiveDimension.coding, "objectives": ["Identify common bug patterns", "Develop systematic debugging", "Improve code reading", "Build testing intuition"], "milestones": [{"name": "Bug Hunter", "requirement": "Complete 5 bug fixes"}, {"name": "Pattern Recognizer", "requirement": "Score 80+ on 3 consecutive"}, {"name": "Debugging Expert", "requirement": "Hard bug fix without hints"}], "recommended_frequency": 3, "estimated_completion_days": 21},
    "improve_writing": {"title": "Clear Writing", "description": "Write with clarity and impact", "target_dimension": CognitiveDimension.writing, "objectives": ["Structure ideas clearly", "Use concise language", "Develop professional tone", "Master different formats"], "milestones": [{"name": "Clear Communicator", "requirement": "Score 70+ on 3 writing"}, {"name": "Pro Writer", "requirement": "Complete all writing categories"}, {"name": "Writing Master", "requirement": "Score 90+ on hard writing"}], "recommended_frequency": 2, "estimated_completion_days": 30},
    "improve_interviews": {"title": "Interview Excellence", "description": "Ace behavioral and technical interviews", "target_dimension": CognitiveDimension.communication, "objectives": ["Structure answers with STAR", "Demonstrate problem-solving", "Show confidence", "Communicate clearly"], "milestones": [{"name": "Interview Ready", "requirement": "Complete 3 interview challenges"}, {"name": "STAR Performer", "requirement": "Score 80+ on behavioral"}, {"name": "Interview Pro", "requirement": "Complete hard interviews"}], "recommended_frequency": 2, "estimated_completion_days": 21},
    "improve_systems_thinking": {"title": "Systems Thinker", "description": "Design scalable systems", "target_dimension": CognitiveDimension.systems_thinking, "objectives": ["Think at scale", "Consider trade-offs", "Design for reliability", "Understand distributed systems"], "milestones": [{"name": "System Aware", "requirement": "Complete 3 system design"}, {"name": "Architecture Thinker", "requirement": "Score 80+ on system design"}, {"name": "Systems Expert", "requirement": "Complete expert system design"}], "recommended_frequency": 2, "estimated_completion_days": 30},
    "improve_decision_making": {"title": "Decisive Thinker", "description": "Make better decisions faster", "target_dimension": CognitiveDimension.decision_making, "objectives": ["Evaluate options systematically", "Consider long-term implications", "Manage uncertainty", "Learn from decisions"], "milestones": [{"name": "Decisive", "requirement": "Complete 5 decision challenges"}, {"name": "Strategic Thinker", "requirement": "Score 85+ on decision making"}, {"name": "Decision Master", "requirement": "Complete hard decisions"}], "recommended_frequency": 3, "estimated_completion_days": 21},
}


async def get_learning_paths(db: AsyncSession, user_id: str) -> list[dict]:
    result = await db.execute(select(LearningPath).where(LearningPath.user_id == user_id, LearningPath.is_active == True))
    paths = result.scalars().all()
    return [{"id": p.id, "title": p.title, "description": p.description, "target_dimension": p.target_dimension.value, "objectives": p.objectives or [], "milestones": p.milestones or [], "recommended_frequency": p.recommended_frequency, "estimated_completion_days": p.estimated_completion_days, "progress_percent": p.progress_percent, "created_at": p.created_at.isoformat()} for p in paths]


async def generate_recommended_paths(db: AsyncSession, user_id: str) -> list[dict]:
    profile = await get_or_create_profile(db, user_id)
    result = await db.execute(select(CognitiveDimensionScore).where(CognitiveDimensionScore.profile_id == profile.id))
    dimensions = {d.dimension: d for d in result.scalars().all()}
    weak_dims = sorted([(d.dimension, d.score) for d in dimensions.values()], key=lambda x: x[1])[:3]

    recommendations = []
    for dim_enum, score in weak_dims:
        if score < 70:
            for key, tmpl in LEARNING_PATH_TEMPLATES.items():
                if tmpl["target_dimension"] == dim_enum:
                    recommendations.append({"template_key": key, "title": tmpl["title"], "description": tmpl["description"], "target_dimension": dim_enum.value, "current_score": round(score, 1), "improvement_potential": round(70 - score, 1), "objectives": tmpl["objectives"], "estimated_days": tmpl["estimated_completion_days"]})
                    break
    return recommendations


async def create_learning_path(db: AsyncSession, user_id: str, template_key: str) -> dict:
    if template_key not in LEARNING_PATH_TEMPLATES:
        return {"error": "Invalid template key"}
    tmpl = LEARNING_PATH_TEMPLATES[template_key]
    path = LearningPath(user_id=user_id, title=tmpl["title"], description=tmpl["description"], target_dimension=tmpl["target_dimension"], objectives=tmpl["objectives"], milestones=tmpl["milestones"], recommended_frequency=tmpl["recommended_frequency"], estimated_completion_days=tmpl["estimated_completion_days"], progress_percent=0.0, is_active=True)
    db.add(path)
    await db.flush()
    return {"id": path.id, "title": path.title, "description": path.description, "target_dimension": path.target_dimension.value, "objectives": path.objectives, "milestones": path.milestones, "recommended_frequency": path.recommended_frequency, "estimated_completion_days": path.estimated_completion_days, "progress_percent": path.progress_percent}
