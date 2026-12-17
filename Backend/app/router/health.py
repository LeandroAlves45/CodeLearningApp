"""Endpoint GET /health."""

from typing import Annotated

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dto.health import HealthOut
from app.service import health_service

# Sem prefixo: /health fica fora da /api/v1.
router = APIRouter(tags=["health"])


@router.get("/health")
def get_health(
    response: Response, db: Annotated[Session, Depends(get_db)]
) -> HealthOut:
    """Indica se a API e a base de dados estão a responder.

    Args:
        response: Resposta HTTP, usada para mudar o status code.
        db: Sessão de base de dados deste pedido.

    Returns:
        O estado da API e da base de dados.
    """
    health: HealthOut = health_service.check_health(db)

    if health.database != "ok":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return health
