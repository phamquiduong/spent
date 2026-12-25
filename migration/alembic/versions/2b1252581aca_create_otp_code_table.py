"""create otp code table

Revision ID: 2b1252581aca
Revises: 08d75f820be1
Create Date: 2026-12-25 14:54:16.633630

"""

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "2b1252581aca"
down_revision: str | Sequence[str] | None = "08d75f820be1"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "otp_code",
        sa.Column("id", sa.BigInteger(), sa.Identity(always=False), primary_key=True),
        # Code and User
        sa.Column("code", sa.String(6), nullable=False),
        sa.Column("user_id", sa.BigInteger(), nullable=False, unique=True),
        # Expiration
        sa.Column("expired_at", sa.DateTime(timezone=True), nullable=False),
        # Foreign Key Constraint
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
    )


def downgrade() -> None:
    op.drop_table("otp_code")
