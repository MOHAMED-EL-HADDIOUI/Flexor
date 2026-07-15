"""Challenge Pipeline — Chain: evaluate → profile → score → predictions → achievements → notifications."""
import logging
from app.core.events import event_bus, EventType, Event
from app.core.database import async_session

logger = logging.getLogger(__name__)


async def on_challenge_evaluated(event: Event):
    """Process challenge evaluation through the full pipeline."""
    user_id = event.payload.get("user_id")
    attempt_id = event.payload.get("attempt_id")
    overall_score = event.payload.get("overall_score")

    if not user_id or not attempt_id:
        return

    logger.info(f"Pipeline: Processing challenge evaluation for user {user_id}")

    async with async_session() as db:
        try:
            # Step 1: Score already updated in route (synchronous)
            # Step 2: Profile already updated in route (synchronous)
            # Step 3: Predictions (async)
            from app.ai.prediction_engine import get_all_predictions
            predictions = await get_all_predictions(db, user_id)
            logger.info(f"Pipeline: Predictions generated for user {user_id}")

            # Step 4: Check achievements
            from app.tasks.achievements import check_achievements
            await check_achievements(user_id)
            logger.info(f"Pipeline: Achievements checked for user {user_id}")

            # Step 5: Decay detection
            from app.ai.analytics_engine import detect_skill_decay
            decay = await detect_skill_decay(db, user_id)
            high_decay = [d for d in decay if d["priority"] >= 4]
            if high_decay:
                logger.info(f"Pipeline: {len(high_decay)} high-priority decay items for user {user_id}")

            await db.commit()
            logger.info(f"Pipeline: Completed for user {user_id}")

        except Exception as e:
            logger.error(f"Pipeline error for user {user_id}: {e}")
            await db.rollback()


def register_pipeline():
    """Register pipeline handlers with the event bus."""
    event_bus.subscribe(EventType.CHALLENGE_EVALUATED, on_challenge_evaluated)
    logger.info("Challenge pipeline registered")


# Auto-register on import
register_pipeline()
