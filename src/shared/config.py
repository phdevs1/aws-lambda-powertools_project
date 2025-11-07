# shared/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    DB_HOST: str = "172.17.0.1"
    DB_PORT: int = 5432
    DB_NAME: str = "serveless1"
    DB_USER: str = "maylo"
    DB_PASSWORD: str = "123"

    @property
    def database_url(self):
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings():
    return Settings()
