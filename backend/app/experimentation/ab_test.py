"""A/B Test Engine — Run and analyze experiments."""
import math
from datetime import datetime, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.experiment import Experiment, ExperimentVariant, ExperimentAssignment, ExperimentEvent


class ABTestEngine:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_experiment(self, name: str, description: str, experiment_type: str, primary_metric: str, variants: list[dict], hypothesis: str | None = None):
        experiment = Experiment(
            name=name, description=description, experiment_type=experiment_type,
            primary_metric=primary_metric, hypothesis=hypothesis,
        )
        self.db.add(experiment)
        await self.db.flush()

        for i, v in enumerate(variants):
            variant = ExperimentVariant(
                experiment_id=experiment.id, name=v["name"],
                weight=v.get("weight", 1.0), is_control=v.get("is_control", i == 0),
                config=v.get("config"),
            )
            self.db.add(variant)
        await self.db.flush()
        return experiment

    async def start_experiment(self, experiment_id: str):
        result = await self.db.execute(select(Experiment).where(Experiment.id == experiment_id))
        exp = result.scalar_one_or_none()
        if exp:
            exp.status = "running"
            exp.started_at = datetime.now(timezone.utc)
            await self.db.flush()
        return exp

    async def record_event(self, experiment_id: str, user_id: str, variant_id: str, event_type: str, value: float = 1.0):
        event = ExperimentEvent(
            experiment_id=experiment_id, user_id=user_id,
            variant_id=variant_id, event_type=event_type, value=value,
        )
        self.db.add(event)
        await self.db.flush()
        return event

    async def get_results(self, experiment_id: str) -> dict:
        result = await self.db.execute(select(Experiment).where(Experiment.id == experiment_id))
        experiment = result.scalar_one_or_none()
        if not experiment:
            return {"error": "Experiment not found"}

        variants_result = await self.db.execute(
            select(ExperimentVariant).where(ExperimentVariant.experiment_id == experiment_id)
        )
        variants = variants_result.scalars().all()

        variant_results = []
        for variant in variants:
            assignments = await self.db.execute(
                select(func.count(ExperimentAssignment.id)).where(
                    ExperimentAssignment.experiment_id == experiment_id,
                    ExperimentAssignment.variant_id == variant.id,
                )
            )
            sample_size = assignments.scalar() or 0

            events = await self.db.execute(
                select(func.count(ExperimentEvent.id), func.avg(ExperimentEvent.value)).where(
                    ExperimentEvent.experiment_id == experiment_id,
                    ExperimentEvent.variant_id == variant.id,
                    ExperimentEvent.event_type == experiment.primary_metric,
                )
            )
            row = events.one()
            conversions = row[0] or 0
            avg_value = float(row[1] or 0)
            conversion_rate = (conversions / sample_size * 100) if sample_size > 0 else 0

            variant_results.append({
                "variant_id": variant.id,
                "name": variant.name,
                "is_control": variant.is_control,
                "sample_size": sample_size,
                "conversions": conversions,
                "conversion_rate": round(conversion_rate, 2),
                "avg_value": round(avg_value, 4),
            })

        significance = self._calculate_significance(variant_results)

        return {
            "experiment_id": experiment.id,
            "name": experiment.name,
            "status": experiment.status,
            "primary_metric": experiment.primary_metric,
            "variants": variant_results,
            "significance": significance,
        }

    def _calculate_significance(self, variant_results: list[dict]) -> dict:
        if len(variant_results) < 2:
            return {"significant": False, "p_value": 1.0}

        control = next((v for v in variant_results if v["is_control"]), variant_results[0])
        treatment = next((v for v in variant_results if not v["is_control"]), variant_results[1])

        if control["sample_size"] == 0 or treatment["sample_size"] == 0:
            return {"significant": False, "p_value": 1.0}

        p1 = control["conversion_rate"] / 100
        p2 = treatment["conversion_rate"] / 100
        n1 = control["sample_size"]
        n2 = treatment["sample_size"]

        p_pool = (p1 * n1 + p2 * n2) / (n1 + n2)
        if p_pool == 0 or p_pool == 1:
            return {"significant": False, "p_value": 1.0}

        se = math.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2))
        if se == 0:
            return {"significant": False, "p_value": 1.0}

        z = (p2 - p1) / se
        p_value = 2 * (1 - self._normal_cdf(abs(z)))
        significant = p_value < 0.05

        lift = ((p2 - p1) / p1 * 100) if p1 > 0 else 0

        return {
            "significant": significant,
            "p_value": round(p_value, 4),
            "z_score": round(z, 4),
            "lift": round(lift, 2),
            "winner": treatment["name"] if significant and p2 > p1 else control["name"] if significant else "none",
        }

    def _normal_cdf(self, x: float) -> float:
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))
