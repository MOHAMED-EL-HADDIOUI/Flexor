"""initial schema

Revision ID: 001_initial
Revises:
Create Date: 2024-01-01 00:00:00
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa

revision: str = "001_initial"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("email", sa.String(255), unique=True, index=True),
        sa.Column("name", sa.String(255)),
        sa.Column("avatar_url", sa.String(500), nullable=True),
        sa.Column("password_hash", sa.String(255), nullable=True),
        sa.Column("cognitive_score", sa.Float, default=0.0),
        sa.Column("level", sa.Enum("beginner", "explorer", "thinker", "strategist", "mastermind"), default="beginner"),
        sa.Column("xp", sa.Integer, default=0),
        sa.Column("streak_days", sa.Integer, default=0),
        sa.Column("last_active_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("ai_dependence_score", sa.Float, default=50.0),
        sa.Column("subscription_tier", sa.Enum("free", "pro", "enterprise"), default="free"),
        sa.Column("timezone", sa.String(50), default="UTC"),
        sa.Column("is_admin", sa.Boolean, default=False),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("updated_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "oauth_accounts",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("provider", sa.Enum("google", "github", "microsoft")),
        sa.Column("provider_user_id", sa.String(255)),
        sa.Column("access_token", sa.Text, nullable=True),
        sa.Column("refresh_token", sa.Text, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "challenges",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("title", sa.String(255)),
        sa.Column("description", sa.Text),
        sa.Column("category", sa.Enum("writing", "coding", "decision", "math", "memory", "communication", "critical_thinking", "bug_fixing", "product_design", "system_design", "presentation", "interview")),
        sa.Column("difficulty", sa.Enum("easy", "medium", "hard", "expert")),
        sa.Column("time_limit_seconds", sa.Integer, default=300),
        sa.Column("prompt", sa.Text),
        sa.Column("expected_answer_type", sa.Enum("text", "code", "multiple_choice"), default="text"),
        sa.Column("sample_solution", sa.Text, nullable=True),
        sa.Column("evaluation_criteria", sa.JSON, nullable=True),
        sa.Column("is_active", sa.Boolean, default=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "challenge_attempts",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("challenge_id", sa.String(36), sa.ForeignKey("challenges.id")),
        sa.Column("answer", sa.Text, nullable=True),
        sa.Column("time_taken_seconds", sa.Integer, nullable=True),
        sa.Column("accuracy_score", sa.Float, nullable=True),
        sa.Column("originality_score", sa.Float, nullable=True),
        sa.Column("reasoning_score", sa.Float, nullable=True),
        sa.Column("speed_score", sa.Float, nullable=True),
        sa.Column("confidence_score", sa.Float, nullable=True),
        sa.Column("overall_score", sa.Float, nullable=True),
        sa.Column("ai_evaluation", sa.JSON, nullable=True),
        sa.Column("status", sa.Enum("in_progress", "submitted", "evaluated"), default="in_progress"),
        sa.Column("used_ai_hint", sa.Boolean, default=False),
        sa.Column("started_at", sa.DateTime(timezone=True)),
        sa.Column("submitted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("evaluated_at", sa.DateTime(timezone=True), nullable=True),
    )

    op.create_table(
        "organizations",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(255)),
        sa.Column("slug", sa.String(255), unique=True, index=True),
        sa.Column("owner_id", sa.String(36), sa.ForeignKey("users.id")),
        sa.Column("subscription_tier", sa.String(50), default="free"),
        sa.Column("settings", sa.JSON, nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
        sa.Column("updated_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "teams",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("organization_id", sa.String(36), sa.ForeignKey("organizations.id", ondelete="CASCADE")),
        sa.Column("name", sa.String(255)),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "team_members",
        sa.Column("team_id", sa.String(36), sa.ForeignKey("teams.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("role", sa.Enum("member", "lead", "admin"), default="member"),
        sa.Column("joined_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "user_achievements",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("achievement_type", sa.Enum("streak_7", "streak_30", "bug_fix_30", "writer_level_5", "critical_thinker", "deep_focus", "no_ai_friday", "first_challenge", "speed_demon", "perfectionist")),
        sa.Column("title", sa.String(255)),
        sa.Column("description", sa.String(500)),
        sa.Column("icon_url", sa.String(500), nullable=True),
        sa.Column("unlocked_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "leaderboard_entries",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("period", sa.Enum("daily", "weekly", "monthly", "all_time")),
        sa.Column("period_start", sa.DateTime(timezone=True)),
        sa.Column("score", sa.Float, default=0.0),
        sa.Column("rank", sa.Integer, nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "user_stats",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("date", sa.Date),
        sa.Column("challenges_completed", sa.Integer, default=0),
        sa.Column("total_time_seconds", sa.Integer, default=0),
        sa.Column("average_score", sa.Float, default=0.0),
        sa.Column("ai_hints_used", sa.Integer, default=0),
        sa.Column("cognitive_score_daily", sa.Float, default=0.0),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "notifications",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE")),
        sa.Column("type", sa.Enum("reminder", "report", "challenge", "streak", "achievement")),
        sa.Column("title", sa.String(255)),
        sa.Column("body", sa.Text),
        sa.Column("read", sa.Boolean, default=False),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "reports",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=True),
        sa.Column("organization_id", sa.String(36), sa.ForeignKey("organizations.id", ondelete="CASCADE"), nullable=True),
        sa.Column("type", sa.Enum("weekly", "monthly", "team")),
        sa.Column("period_start", sa.Date),
        sa.Column("period_end", sa.Date),
        sa.Column("data", sa.JSON, nullable=True),
        sa.Column("generated_at", sa.DateTime(timezone=True)),
    )

    op.create_table(
        "audit_logs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("user_id", sa.String(36), sa.ForeignKey("users.id", ondelete="SET NULL"), nullable=True),
        sa.Column("action", sa.String(100)),
        sa.Column("resource_type", sa.String(100)),
        sa.Column("resource_id", sa.String(36), nullable=True),
        sa.Column("metadata", sa.JSON, nullable=True),
        sa.Column("ip_address", sa.String(45), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True)),
    )


def downgrade() -> None:
    op.drop_table("audit_logs")
    op.drop_table("reports")
    op.drop_table("notifications")
    op.drop_table("user_stats")
    op.drop_table("leaderboard_entries")
    op.drop_table("user_achievements")
    op.drop_table("team_members")
    op.drop_table("teams")
    op.drop_table("organizations")
    op.drop_table("challenge_attempts")
    op.drop_table("challenges")
    op.drop_table("oauth_accounts")
    op.drop_table("users")
