"""Configuração lida de variáveis de ambiente (ou do .env local)."""

from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    # Padrão seguro: sem APP_ENV definido, a aplicação age como produção.
    app_env: Literal["development", "production"] = "production"
    # Origens separadas por vírgula. Vazio = nenhuma origem externa.
    allowed_origins: str = ""

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

    @property
    def cors_origins(self) -> list[str]:
        origins = (item.strip().rstrip("/") for item in self.allowed_origins.split(","))
        # "*" é descartado de propósito: o CORS deve listar origens explícitas.
        return [origin for origin in origins if origin and origin != "*"]
