"""initial empty revision.

Revision ID: db4eab1351d9
Revises:
Create Date: 2026-12-17 15:16:17.999186

"""

from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = "db4eab1351d9"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
