"""create matkul table

Revision ID: 001_create_matkul
Revises:
Create Date: 2026-12-11 11:25:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "001_create_matkul"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "matkul",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("kode", sa.String(length=12), nullable=False),
        sa.Column("nama", sa.Text(), nullable=False),
        sa.Column("sks", sa.Integer(), nullable=False),
        sa.CheckConstraint("sks BETWEEN 1 AND 6", name="ck_matkul_sks_range"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("kode"),
    )


def downgrade() -> None:
    op.drop_table("matkul")
