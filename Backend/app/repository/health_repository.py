"""Consulta mínima para provar que a base de dados responde."""

from sqlalchemy import text
from sqlalchemy.orm import Session


def ping(db: Session) -> None:
    """Executa SELECT 1 na base de dados.

    Args:
        db: Sessão aberta para este pedido.

    Raises:
        sqlalchemy.exc.OperationalError: Se não for possível ligar à base de dados.
    """
    db.execute(text("SELECT 1"))
