"""create send mail histories table

Revision ID: d0833e0e64fc
Revises: 2b1252581aca
Create Date: 2026-12-25 14:57:03.142982

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "d0833e0e64fc"
down_revision: str | Sequence[str] | None = "2b1252581aca"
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
        "send_mail_histories",
        sa.Column("id", sa.Uuid(), nullable=False, primary_key=True),
        # Mail Info
        sa.Column("to", sa.ARRAY(sa.String(255)), nullable=False),
        sa.Column("subject", sa.String(255), nullable=False),
        sa.Column("html_content", sa.Text(), nullable=False),
        # Status
        sa.Column("status", task_status_enum, nullable=False),
        # Tracking
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("send_mail_histories")
