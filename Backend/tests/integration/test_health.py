"""Testes do endpoint GET /health."""

from fastapi.testclient import TestClient


def test_health_returns_ok_when_database_answers(client: TestClient) -> None:
    """Devolve 200 e ok/ok quando o PostgreSQL responde."""
    # Arrange
    # 1. Nada a preparar: a fixture client já liga a app à base de dados de testes.

    # Act
    response = client.get("/health")

    # Assert
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_returns_503_when_database_is_unreachable(
    client_without_database: TestClient,
) -> None:
    """Devolve 503 e degraded/unavailable quando a base de dados falha."""
    # Arrange
    # 1. Nada a preparar: a fixture client_without_database aponta para uma porta onde
    #    nada responde.

    # Act
    response = client_without_database.get("/health")

    # Assert
    assert response.status_code == 503
    assert response.json() == {"status": "degraded", "database": "unavailable"}
