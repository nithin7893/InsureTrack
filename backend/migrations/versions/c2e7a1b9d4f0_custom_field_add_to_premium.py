"""custom field add to premium

Revision ID: c2e7a1b9d4f0
Revises: f3a1c9d2b7e4
Create Date: 2026-12-08 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c2e7a1b9d4f0'
down_revision: Union[str, None] = 'f3a1c9d2b7e4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'custom_fields',
        sa.Column('add_to_premium', sa.Boolean(), nullable=True, server_default=sa.false()),
    )


def downgrade() -> None:
    op.drop_column('custom_fields', 'add_to_premium')
