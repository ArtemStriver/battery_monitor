from pathlib import Path

from pydantic_settings import BaseSettings

"""
Файл конфигурации приложения.
Содержит глобальные параметры, подтягивая их из .env файла.
"""

BASE_DIR = Path(__file__).parent.parent

class Settings(BaseSettings):
    DB_HOST: str
    DB_PORT: str
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    MAX_BATTERIES_PER_DEVICE: int

    @property
    def DATABASE_URL(self):
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        env_file = ".env"

settings = Settings()
