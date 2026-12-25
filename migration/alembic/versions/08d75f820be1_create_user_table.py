"""create user table

Revision ID: 08d75f820be1
Revises:
Create Date: 2026-12-25 14:37:58.477429

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "08d75f820be1"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

language_enum = sa.Enum(
    "vi",
    "en",
    "ja",
    name="language",
    native_enum=True,
)


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.BigInteger(), sa.Identity(always=False), primary_key=True),
        # Username
        sa.Column("username", sa.String(255), nullable=False, unique=True),
        # Email
        sa.Column("email", sa.String(255), nullable=True, unique=True),
        sa.Column("email_verified", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("google_id", sa.String(255), nullable=True, unique=True),
        # Phone number
        sa.Column("phone_number", sa.String(16), nullable=True, unique=True),
        # Password
        sa.Column("password", sa.String(128), nullable=False),
        # Status and Permission
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.true()),
        sa.Column("is_superuser", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("is_staff", sa.Boolean(), nullable=False, server_default=sa.false()),
        # Personal info
        sa.Column("first_name", sa.String(128), nullable=True),
        sa.Column("middle_name", sa.String(128), nullable=True),
        sa.Column("last_name", sa.String(128), nullable=True),
        sa.Column("language", language_enum, nullable=False, server_default=sa.text("'vi'")),
        # Tracking
        sa.Column("last_login", sa.DateTime(timezone=True), nullable=True),
        sa.Column("date_joined", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("last_password_change", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        # Telegram
        sa.Column("telegram_bot_token", sa.String(255), nullable=True),
        sa.Column("telegram_chat_id", sa.String(255), nullable=True),
    )


def downgrade() -> None:
    op.drop_table("users")
