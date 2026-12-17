"""Fixtures partilhadas: base de dados de testes e cliente HTTP."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings
from app.core.database import get_db
from app.main import app

# Porta 1 no próprio PC: nada escuta lá, por isso a ligação é recusada de imediato.
# 127.0.0.1 e não localhost, para o driver não tentar IPv6 e IPv4 seguidos.
UNREACHABLE_DATABASE_URL = "postgresql+psycopg://nobody:nobody@127.0.0.1:1/nothing"


@pytest.fixture(scope="session")
def test_engine() -> Iterator[Engine]:
    """Cria um engine para a base de dados de testes, partilhado pela sessão pytest.

    Yields:
        Engine ligado a TEST_DATABASE_URL.
    """
    engine = create_engine(get_settings().test_database_url)
    yield engine
    engine.dispose()


def _client_for(engine: Engine) -> Iterator[TestClient]:
    """Devolve um TestClient cujo get_db usa o engine indicado.

    Args:
        engine: Engine que as sessões dos pedidos vão usar.

    Yields:
        Cliente HTTP para a aplicação.
    """
    testing_session_local = sessionmaker(
        bind=engine,
        class_=Session,
    )

    def override_get_db() -> Iterator[Session]:
        with testing_session_local() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as client:
            yield client
    finally:
        app.dependency_overrides.pop(get_db, None)


@pytest.fixture
def client(test_engine: Engine) -> Iterator[TestClient]:
    """Cliente HTTP ligado à base de dados de testes.

    Args:
        test_engine: Engine da base de dados de testes.

    Yields:
        Cliente HTTP para a aplicação.
    """
    yield from _client_for(test_engine)


@pytest.fixture
def client_without_database() -> Iterator[TestClient]:
    """Cliente HTTP cuja base de dados não responde.

    Yields:
        Cliente HTTP para a aplicação.
    """
    engine = create_engine(UNREACHABLE_DATABASE_URL)

    try:
        yield from _client_for(engine)
    finally:
        engine.dispose()
