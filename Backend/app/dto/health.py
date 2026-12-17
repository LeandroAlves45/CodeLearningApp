"""DTO de resposta do endpoint de saúde."""

from typing import Literal

from pydantic import BaseModel


class HealthOut(BaseModel):
    """Estado da API e da ligação à base de dados.

    Attributes:
        status: "ok" quando tudo responde, "degraded" quando a base de dados falha.
        database: "ok" ou "unavailable".
    """

    # Literal limita os valores possíveis: um erro de escrita como "Ok" falha na
    # validação em vez de chegar ao cliente. Valores do PRD FR-1 e do ARCHITECTURE 3.
    status: Literal["ok", "degraded"]
    database: Literal["ok", "unavailable"]
