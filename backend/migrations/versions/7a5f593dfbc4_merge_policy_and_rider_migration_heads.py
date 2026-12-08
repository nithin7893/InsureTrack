"""merge policy and rider migration heads

Revision ID: 7a5f593dfbc4
Revises: a9c4e2f7b1d8, e1b2c3d4f5a6
Create Date: 2026-12-09 00:35:56.870081

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7a5f593dfbc4'
down_revision: Union[str, None] = ('a9c4e2f7b1d8', 'e1b2c3d4f5a6')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass