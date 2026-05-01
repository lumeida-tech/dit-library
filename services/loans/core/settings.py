from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    APP_NAME: str  = "Loans Service"
    DEBUG:    bool = False

    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]

    POSTGRES_HOST:     str = "localhost"
    POSTGRES_PORT:     int = 5432
    POSTGRES_USER:     str
    POSTGRES_PASSWORD: str
    POSTGRES_DB:       str

    # Partagé avec le service users pour valider les JWT
    SECRET_KEY: str

    # URLs internes pour appels inter-services
    USERS_SERVICE_URL: str = "http://users-api:8000"
    BOOKS_SERVICE_URL: str = "http://books-api:8000"


settings = Settings()
