from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

from utils.encrypter import Encrypter

BASE_PATH = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    ENV: str
    BOT_TOKEN: SecretStr
    OPENAI_KEY: SecretStr
    ENCRYPTION_KEY: SecretStr

    model_config = SettingsConfigDict(
        env_file=BASE_PATH / ".env", env_file_encoding="utf-8"
    )


class DevSettings(Settings):
    pass


class ProdSettings(Settings):
    pass


@lru_cache
def get_settings() -> Settings:
    base = Settings()

    if base.ENV.lower() == "test":
        return DevSettings()

    return ProdSettings()

@lru_cache
def get_encrypter() -> Encrypter:
    base = get_settings()

    return Encrypter(base)
