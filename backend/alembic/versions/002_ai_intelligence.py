"""AI Intelligence tables

Revision ID: 002_ai_intelligence
Revises: 001_initial
Create Date: 2026-07-14 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "002_ai_intelligence"
down_revision: Union[str, None] = "001_initial"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Cognitive Profiles
    op.create_table(
        "cognitive_profiles",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id"), unique=True),
        sa.Column("overall_score", sa.Float, default=50.0),
        sa.Column("learning_velocity", sa.Float, default=1.0),
        sa.Column("fatigue_score", sa.Float, default=0.0),
        sa.Column("engagement_score", sa.Float, default=50.0),
        sa.Column("streak_resilience", sa.Float, default=50.0),
        sa.Column("challenge_preference", sa.JSON, nullable=True),
        sa.Column("last_analysis_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Cognitive Dimension Scores
    op.create_table(
        "cognitive_dimension_scores",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("profile_id", sa.String(36), sa.ForeignKey("cognitive_profiles.id")),
        sa.Column("dimension", sa.String(50), nullable=False),
        sa.Column("score", sa.Float, default=50.0),
        sa.Column("confidence_interval", sa.Float, default=20.0),
        sa.Column("trend", sa.String(20), default="stable"),
        sa.Column("improvement_rate", sa.Float, default=0.0),
        sa.Column("sessions_count", sa.Integer, default=0),
        sa.Column("last_practiced_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Skill Decay
    op.create_table(
        "skill_decay",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("dimension", sa.String(50), nullable=False),
        sa.Column("current_score", sa.Float),
        sa.Column("predicted_score", sa.Float),
        sa.Column("days_since_practice", sa.Integer, default=0),
        sa.Column("retention_rate", sa.Float, default=1.0),
        sa.Column("decay_rate", sa.Float, default=0.05),
        sa.Column("recommended_review_date", sa.DateTime(timezone=True), nullable=True),
        sa.Column("priority", sa.Integer, default=0),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Learning Paths
    op.create_table(
        "learning_paths",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("title", sa.String(255)),
        sa.Column("description", sa.String(500)),
        sa.Column("target_dimension", sa.String(50)),
        sa.Column("objectives", sa.JSON, nullable=True),
        sa.Column("milestones", sa.JSON, nullable=True),
        sa.Column("recommended_frequency", sa.Integer, default=3),
        sa.Column("estimated_completion_days", sa.Integer, default=30),
        sa.Column("progress_percent", sa.Float, default=0.0),
        sa.Column("is_active", sa.Boolean, default=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Predictions
    op.create_table(
        "predictions",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("prediction_type", sa.String(100)),
        sa.Column("predicted_value", sa.Float),
        sa.Column("confidence", sa.Float),
        sa.Column("explanation", sa.String(1000), nullable=True),
        sa.Column("factors", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
    )

    # User Memories
    op.create_table(
        "user_memories",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("category", sa.String(50)),
        sa.Column("key", sa.String(255)),
        sa.Column("value", sa.Text),
        sa.Column("confidence", sa.Float, default=0.8),
        sa.Column("last_referenced", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Conversations
    op.create_table(
        "conversations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("title", sa.String(255), default="New Conversation"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Conversation Messages
    op.create_table(
        "conversation_messages",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("conversation_id", sa.String(36), sa.ForeignKey("conversations.id")),
        sa.Column("role", sa.String(20)),
        sa.Column("content", sa.Text),
        sa.Column("metadata", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=True),
    )

    # Add indexes
    op.create_index("ix_cognitive_dimension_scores_profile", "cognitive_dimension_scores", ["profile_id"])
    op.create_index("ix_skill_decay_user", "skill_decay", ["user_id"])
    op.create_index("ix_learning_paths_user", "learning_paths", ["user_id"])
    op.create_index("ix_predictions_user", "predictions", ["user_id"])
    op.create_index("ix_user_memories_user", "user_memories", ["user_id"])
    op.create_index("ix_conversations_user", "conversations", ["user_id"])
    op.create_index("ix_conversation_messages_conv", "conversation_messages", ["conversation_id"])


def downgrade() -> None:
    op.drop_table("conversation_messages")
    op.drop_table("conversations")
    op.drop_table("user_memories")
    op.drop_table("predictions")
    op.drop_table("learning_paths")
    op.drop_table("skill_decay")
    op.drop_table("cognitive_dimension_scores")
    op.drop_table("cognitive_profiles")
