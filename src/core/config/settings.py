from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # ? General settings
    PROJECT_NAME: str = "Backend-api"
    PROJECT_DESCRIPTION : str =""
    PROJECT_VERSION : str = "1.0.0"
    ENVIRONMENT : str
    DEBUG: bool = True
    ENVIRONMENT: str = "development"  # or "production" or "staging"

    # ? Server
    HOST: str = "0.0.0.0"
    EXTERNAL_BACKEND_PORT: str
    INTERNAL_BACKEND_PORT: str = 8000

    # ? JWT / Security Settings
    JWT_SECRET_KEY: str  # alias for SECRET_KEY in .env
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 90

    # ? PostgreSQL Database
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    EXTERNAL_POSTGRES_PORT: int
    INTERNAL_POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_DB_DIALECT: str

    # ? InfluxDB
    INFLUXDB_URL: str
    INFLUXDB_TOKEN: str
    INFLUXDB_ORG: str
    INFLUXDB_BUCKET: str

    # ? CORS settings
    CORS_ORIGINS: str = "*"
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: str = "*"
    CORS_ALLOW_HEADERS: str = "*"

    # ? Logging
    LOKI_URL: str = "http://localhost:3100/loki/api/v1/push"
    LOG_LEVEL: str = "info" #s
    SEND_LOGS_TO_LOKI: bool = False

    # ? this property is generated dynamically
    @property
    def POSTGRES_DB_URI(self) -> str:
        return (
            f"{self.POSTGRES_DB_DIALECT}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.INTERNAL_POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    # ? Parsed CORS properties
    @property
    def CORS_ALLOWED_ORIGINS(self) -> List[str]:
        return [
            origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()
        ]

    @property
    def CORS_ALLOWED_METHODS(self) -> List[str]:
        return [
            method.strip()
            for method in self.CORS_ALLOW_METHODS.split(",")
            if method.strip()
        ]

    @property
    def CORS_ALLOWED_HEADERS(self) -> List[str]:
        return [
            header.strip()
            for header in self.CORS_ALLOW_HEADERS.split(",")
            if header.strip()
        ]

    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore"


settings = Settings()
