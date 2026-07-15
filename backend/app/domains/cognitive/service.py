"""Cognitive Domain — Business logic for cognitive profiling."""
from sqlalchemy.ext.asyncio import AsyncSession
from app.ai.cognitive_profile import get_cognitive_profile, get_dimension_summary
from app.ai.challenge_engine import get_adaptive_challenge
from app.ai.scoring_engine import calculate_fitness_score, get_fitness_history
from app.ai.analytics_engine import detect_skill_decay, get_decay_alerts, get_retention_forecast
from app.ai.prediction_engine import get_all_predictions, predict_skill_growth
from app.ai.recommendation_engine import get_learning_paths, generate_recommended_paths, create_learning_path


class CognitiveService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_profile(self, user_id: str):
        return await get_cognitive_profile(self.db, user_id)

    async def get_dimensions(self, user_id: str):
        return await get_dimension_summary(self.db, user_id)

    async def get_next_challenge(self, user_id: str):
        return await get_adaptive_challenge(self.db, user_id)

    async def get_fitness(self, user_id: str, period: str = "all_time"):
        return await calculate_fitness_score(self.db, user_id, period)

    async def get_fitness_history(self, user_id: str, days: int = 30):
        return await get_fitness_history(self.db, user_id, days)

    async def get_decay(self, user_id: str):
        return await detect_skill_decay(self.db, user_id)

    async def get_decay_alerts(self, user_id: str):
        return await get_decay_alerts(self.db, user_id)

    async def get_decay_forecast(self, user_id: str, days: int = 30):
        return await get_retention_forecast(self.db, user_id, days)

    async def get_predictions(self, user_id: str):
        return await get_all_predictions(self.db, user_id)

    async def get_growth(self, user_id: str, dimension: str):
        return await predict_skill_growth(self.db, user_id, dimension)

    async def get_learning_paths(self, user_id: str):
        return await get_learning_paths(self.db, user_id)

    async def get_recommended_paths(self, user_id: str):
        return await generate_recommended_paths(self.db, user_id)

    async def create_path(self, user_id: str, template_key: str):
        return await create_learning_path(self.db, user_id, template_key)
