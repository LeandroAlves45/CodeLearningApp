"""Engine, fábrica de sessões, dependências get_db e Base declarativa."""

from collections.abc import Iterator

from sqlalchemy import MetaData, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import get_settings

# Nomes previsíveis para constraints, para o Alembic gerar migrations estáveis.
NAMING_CONVENTION = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

# Um engine por processo: guarda o pool de ligações e é partilhado por todos os pedidos.
engine = create_engine(get_settings().database_url)
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Classe base de todos os modelos ORM."""

    metadata = MetaData(naming_convention=NAMING_CONVENTION)


def get_db() -> Iterator[Session]:
    """Abre uma sessão por pedido e fecha-a no fim.

    Yields:
        Uma sessão ligada ao engine da aplicação.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
