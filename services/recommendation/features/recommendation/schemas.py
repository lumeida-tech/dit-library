from pydantic import BaseModel


class RecommendedBook(BaseModel):
    book_id: str
    score:   float


class RecommendationResponse(BaseModel):
    user_id:         str
    recommendations: list[RecommendedBook]


class TrainResponse(BaseModel):
    message: str
