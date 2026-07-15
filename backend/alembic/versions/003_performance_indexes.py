"""Performance indexes

Revision ID: 003_performance_indexes
Revises: 002_ai_intelligence
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op

revision: str = "003_performance_indexes"
down_revision: Union[str, None] = "002_ai_intelligence"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Challenge attempts composite indexes
    op.create_index("ix_attempts_user_status", "challenge_attempts", ["user_id", "status"])
    op.create_index("ix_attempts_user_evaluated", "challenge_attempts", ["user_id", "evaluated_at"])
    op.create_index("ix_attempts_challenge_status", "challenge_attempts", ["challenge_id", "status"])

    # User stats indexes
    op.create_index("ix_user_stats_user_date", "user_stats", ["user_id", "date"])

    # Notifications indexes
    op.create_index("ix_notifications_user_read", "notifications", ["user_id", "read"])

    # Leaderboard indexes
    op.create_index("ix_leaderboard_period_score", "leaderboard_entries", ["period", "score"])

    # Cognitive dimension scores
    op.create_index("ix_dimension_scores_dimension", "cognitive_dimension_scores", ["dimension"])

    # Skill decay
    op.create_index("ix_skill_decay_priority", "skill_decay", ["priority"])

    # Conversations
    op.create_index("ix_conversations_user_updated", "conversations", ["user_id", "updated_at"])

    # Partial index: active challenges
    op.create_index("ix_challenges_active", "challenges", ["is_active"], postgresql_where="is_active = true")

    # Partial index: unread notifications
    op.create_index("ix_notifications_unread", "notifications", ["user_id"], postgresql_where="read = false")


def downgrade() -> None:
    op.drop_index("ix_notifications_unread")
    op.drop_index("ix_challenges_active")
    op.drop_index("ix_conversations_user_updated")
    op.drop_index("ix_skill_decay_priority")
    op.drop_index("ix_dimension_scores_dimension")
    op.drop_index("ix_leaderboard_period_score")
    op.drop_index("ix_notifications_user_read")
    op.drop_index("ix_user_stats_user_date")
    op.drop_index("ix_attempts_user_evaluated")
    op.drop_index("ix_attempts_user_status")
    op.drop_index("ix_attempts_challenge_status")
