"""Coach Evaluator — Evaluate AI coaching quality."""
from datetime import datetime, timezone, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.conversation import Conversation, ConversationMessage
from app.models.challenge import ChallengeAttempt, AttemptStatus


class CoachEvaluator:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_quality_metrics(self, user_id: str) -> dict:
        convs_result = await self.db.execute(
            select(Conversation).where(Conversation.user_id == user_id)
        )
        conversations = convs_result.scalars().all()

        total_messages = 0
        coach_messages = 0
        user_messages = 0
        total_sessions = len(conversations)

        for conv in conversations:
            msgs_result = await self.db.execute(
                select(ConversationMessage).where(ConversationMessage.conversation_id == conv.id)
            )
            msgs = msgs_result.scalars().all()
            total_messages += len(msgs)
            coach_messages += len([m for m in msgs if m.role == "coach"])
            user_messages += len([m for m in msgs if m.role == "user"])

        avg_messages_per_session = total_messages / max(total_sessions, 1)
        engagement_score = min(100, avg_messages_per_session * 10)

        attempts_result = await self.db.execute(
            select(ChallengeAttempt).where(
                ChallengeAttempt.user_id == user_id,
                ChallengeAttempt.status == AttemptStatus.evaluated,
            ).order_by(ChallengeAttempt.evaluated_at.desc()).limit(20)
        )
        recent_attempts = attempts_result.scalars().all()

        independent_count = len([a for a in recent_attempts if not a.used_ai_hint])
        independence_rate = (independent_count / max(len(recent_attempts), 1)) * 100

        if recent_attempts:
            first_half = recent_attempts[:len(recent_attempts)//2]
            second_half = recent_attempts[len(recent_attempts)//2:]
            first_avg = sum(a.overall_score or 0 for a in first_half) / max(len(first_half), 1)
            second_avg = sum(a.overall_score or 0 for a in second_half) / max(len(second_half), 1)
            improvement = second_avg - first_avg
        else:
            improvement = 0

        return {
            "total_sessions": total_sessions,
            "total_messages": total_messages,
            "avg_messages_per_session": round(avg_messages_per_session, 1),
            "engagement_score": round(engagement_score, 1),
            "independence_rate": round(independence_rate, 1),
            "improvement_after_coaching": round(improvement, 1),
            "recommendation": self._get_recommendation(engagement_score, independence_rate, improvement),
        }

    async def compare_strategies(self, strategy_a_user_ids: list[str], strategy_b_user_ids: list[str]) -> dict:
        metrics_a = []
        for uid in strategy_a_user_ids[:10]:
            m = await self.get_quality_metrics(uid)
            metrics_a.append(m)

        metrics_b = []
        for uid in strategy_b_user_ids[:10]:
            m = await self.get_quality_metrics(uid)
            metrics_b.append(m)

        avg_a = {k: sum(m[k] for m in metrics_a) / max(len(metrics_a), 1) for k in ["engagement_score", "independence_rate", "improvement_after_coaching"]}
        avg_b = {k: sum(m[k] for m in metrics_b) / max(len(metrics_b), 1) for k in ["engagement_score", "independence_rate", "improvement_after_coaching"]}

        return {"strategy_a": avg_a, "strategy_b": avg_b, "winner": "a" if avg_a["improvement_after_coaching"] > avg_b["improvement_after_coaching"] else "b"}

    def _get_recommendation(self, engagement: float, independence: float, improvement: float) -> str:
        if engagement > 70 and independence > 60 and improvement > 0:
            return "Excellent coaching quality"
        elif engagement < 30:
            return "Low engagement — consider more interactive prompts"
        elif independence < 40:
            return "Low independence — coach may be giving too many hints"
        elif improvement < 0:
            return "Negative improvement — review coaching strategy"
        else:
            return "Moderate quality — monitor and iterate"
