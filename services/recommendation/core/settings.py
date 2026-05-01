from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    APP_NAME: str  = "Recommendation Service"
    DEBUG:    bool = False

    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]

    # Partagé avec le service users pour valider les JWT
    SECRET_KEY: str

    # URLs internes pour récupérer les données d'entraînement
    LOANS_SERVICE_URL: str = "http://loans-api:8000"
    BOOKS_SERVICE_URL: str = "http://books-api:8000"

    # Nombre de recommandations retournées par défaut
    N_RECOMMENDATIONS: int = 5

    # Chemin vers le modèle entraîné (monté via volume Docker depuis ml/)
    MODEL_PATH: str = "/models/recommender.pkl"


settings = Settings()
