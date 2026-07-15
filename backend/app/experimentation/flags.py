"""Feature Flags — Toggle features without code changes."""
import hashlib
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.experiment import Experiment, ExperimentVariant, ExperimentAssignment


class FeatureFlags:
    def __init__(self, db: AsyncSession):
        self.db = db
        self._cache: dict[str, dict] = {}

    async def is_enabled(self, flag_name: str, user_id: str | None = None) -> bool:
        if flag_name in self._cache:
            flag = self._cache[flag_name]
            if flag["status"] != "running":
                return flag.get("default_value", False)
        else:
            result = await self.db.execute(
                select(Experiment).where(Experiment.name == flag_name, Experiment.experiment_type == "feature_flag")
            )
            flag = result.scalar_one_or_none()
            if not flag:
                return False
            self._cache[flag_name] = {"status": flag.status, "default_value": False}

        if flag["status"] != "running":
            return False

        if user_id:
            variant = await self.get_variant(flag_name, user_id)
            return variant is not None and variant.get("config", {}).get("enabled", False)

        return True

    async def get_variant(self, flag_name: str, user_id: str) -> dict | None:
        result = await self.db.execute(
            select(Experiment).where(Experiment.name == flag_name)
        )
        experiment = result.scalar_one_or_none()
        if not experiment:
            return None

        variants_result = await self.db.execute(
            select(ExperimentVariant).where(ExperimentVariant.experiment_id == experiment.id)
        )
        variants = variants_result.scalars().all()
        if not variants:
            return None

        assignment_result = await self.db.execute(
            select(ExperimentAssignment).where(
                ExperimentAssignment.experiment_id == experiment.id,
                ExperimentAssignment.user_id == user_id,
            )
        )
        assignment = assignment_result.scalar_one_or_none()

        if assignment:
            variant = next((v for v in variants if v.id == assignment.variant_id), None)
            if variant:
                return {"variant_id": variant.id, "name": variant.name, "config": variant.config}

        idx = ExperimentAssignment.deterministic_assignment(experiment.id, user_id, len(variants))
        variant = variants[idx]

        assignment = ExperimentAssignment(
            experiment_id=experiment.id,
            user_id=user_id,
            variant_id=variant.id,
        )
        self.db.add(assignment)
        await self.db.flush()

        return {"variant_id": variant.id, "name": variant.name, "config": variant.config}

    def clear_cache(self):
        self._cache.clear()
