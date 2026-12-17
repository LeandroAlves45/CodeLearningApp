"""Regra que transforma o resultado do ping no estado de saúde da API."""

from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from app.dto.health import HealthOut
from app.repository import health_repository


def check_health(db: Session) -> HealthOut:
    """Verifica a ligação à base de dados e devolve o estado.

    Args:
        db: Sessão aberta para este pedido.

    Returns:
        HealthOut com "ok" ou com "degraded" e "unavailable".
    """
    try:
        health_repository.ping(db)
    except OperationalError:
        return HealthOut(status="degraded", database="unavailable")

    return HealthOut(status="ok", database="ok")
