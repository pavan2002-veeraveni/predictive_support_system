
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.fit_model import predict_fit_score

router = APIRouter()

class CandidateInput(BaseModel):
    experience: float
    technical_score: float
    communication_score: float
    skill_match: float

@router.post("/predict-fit")
def predict(candidate: CandidateInput):
    result = predict_fit_score(candidate.dict())
    return result
