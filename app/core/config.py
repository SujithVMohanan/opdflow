from functools import lru_cache

from pydantic_settings import (
    BaseSettings, 
    SettingsConfigDict
)


class Settings(BaseSettings):

    APP_NAME                          : str = "OPD Flow"
    APP_ENV                           : str = "development"
    DEBUG                             : bool = False
    MONGODB_URL                       : str
    MONGODB_DB                        : str
    JWT_SECRET_KEY                    : str
    JWT_ALGORITHM                     : str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES   : int = 30
    FRONTEND_ORIGIN                   : str = "http://localhost:3000"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()