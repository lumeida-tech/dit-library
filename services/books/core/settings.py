from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    APP_NAME: str  = "Books Service"
    DEBUG:    bool = False

    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]

    POSTGRES_HOST:     str = "localhost"
    POSTGRES_PORT:     int = 5432
    POSTGRES_USER:     str
    POSTGRES_PASSWORD: str
    POSTGRES_DB:       str

    # Partagé avec le service users pour valider les JWT
    SECRET_KEY: str

    # MinIO (images des livres)
    MINIO_ENDPOINT:   str  = "minio:9000"
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET:     str  = "books"
    MINIO_SECURE:     bool = False
    MINIO_PUBLIC_URL: str  = "http://localhost:9000"


settings = Settings()
