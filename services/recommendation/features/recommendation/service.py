from features.recommendation.schemas import RecommendationResponse

# Le modèle est monté via volume Docker depuis ml/models/ → settings.MODEL_PATH


class RecommendationService:

    async def recommend(self, user_id: str) -> RecommendationResponse:
        raise NotImplementedError

    async def train(self) -> str:
        # Lance dvc repro depuis le container ml-runner, pas depuis ce service
        raise NotImplementedError
