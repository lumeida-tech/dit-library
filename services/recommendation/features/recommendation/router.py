from fastapi import APIRouter, Depends

from core.guards import get_current_user, require_admin
from features.recommendation.schemas import RecommendationResponse, TrainResponse
from features.recommendation.service import RecommendationService

router = APIRouter(prefix="/recommendations", tags=["Recommendations"])

_service = RecommendationService()


@router.get("/{user_id}", response_model=RecommendationResponse)
async def get_recommendations(
    user_id: str,
    _: dict = Depends(get_current_user),
) -> RecommendationResponse:
    return await _service.recommend(user_id)


@router.post("/train", response_model=TrainResponse)
async def trigger_training(
    _: dict = Depends(require_admin),
) -> TrainResponse:
    message = await _service.train()
    return TrainResponse(message=message)
