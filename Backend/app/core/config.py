"""Configuração da aplicação lida de variáveis de ambiente do ficheiro .env."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class Settings(BaseSettings):
    """Valores de configuração validados no arranque.

    Attributes:
        database_url: URL SQLAlchemy da base de dados da aplicação.
        test_database_url: URL SQLAlchemy da base de dados de testes.
    """

    # extra="ignore" porque o mesmo .env tem POSTGRES_* para o Docker, que não são
    # campos.
    # Com o valor por omissão ("forbid") essas chaves davam ValidationError no arranque.
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Sem valor por omissão: se falhar no .env, a app falha logo com o nome da variável.
    database_url: str
    test_database_url: str


@lru_cache
def get_settings() -> Settings:
    """Devolve a configuração, lida uma única vez por processo.

    Returns:
        A instância de Settings partilhada.
    """
    return Settings()
