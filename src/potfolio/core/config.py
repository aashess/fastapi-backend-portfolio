from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

class Setting(BaseSettings):
    app_name: str = "portfolio"
    app_env: str = "development"

    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra='ignore'
    )

@lru_cache
def get_settings() -> Setting:
    return Setting()

