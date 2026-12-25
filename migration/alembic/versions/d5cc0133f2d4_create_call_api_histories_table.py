"""create call api histories table

Revision ID: d5cc0133f2d4
Revises: d0833e0e64fc
Create Date: 2026-12-25 14:59:17.165269

"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "d5cc0133f2d4"
down_revision: str | Sequence[str] | None = "d0833e0e64fc"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

task_status_enum = sa.Enum(
    "pending",
    "running",
    "success",
    "failed",
    name="task_status",
    native_enum=True,
)


def upgrade() -> None:
    op.create_table(
        "call_api_histories",
        sa.Column("id", sa.Uuid(), nullable=False, primary_key=True),
        # Request Info
        sa.Column("url", sa.String(1024), nullable=False),
        sa.Column("request", postgresql.JSONB(), nullable=False),
        # Response Info
        sa.Column("response_code", sa.SmallInteger(), nullable=True),
        sa.Column("response_body", postgresql.JSONB(), nullable=True),
        # Status
        sa.Column("status", task_status_enum, nullable=False),
        # Tracking
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("call_api_histories")
