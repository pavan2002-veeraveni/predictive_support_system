import os
import joblib
import numpy as np
from app.services.llm_service import generate_ai_reasoning
import pandas as pd
import logging

logger = logging.getLogger(__name__)

# 🔥 Safe absolute path loading
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "fit_model.pkl")

try:
    model = joblib.load(MODEL_PATH)
except Exception:
    model = None


def predict_fit_score(data):

    if model is None:
        return {"error": "Model not trained yet."}

    features = pd.DataFrame([{
        "experience": data["experience"],
        "technical_score": data["technical_score"],
        "communication_score": data["communication_score"],
        "skill_match": data["skill_match"]
    }]) 

    prediction = model.predict_proba(features)[0][1]

    fit_percentage = round(prediction * 100, 2)
    fit_percentage_str = f"{fit_percentage}%"

    recommendation = (
        "Strong Hire" if fit_percentage > 75
        else "Moderate" if fit_percentage > 60
        else "Risky"
    )

    logger.info(
        "prediction_completed",
        extra={
            "extra_data": {
                "event": "prediction_completed",
                "fit_percentage": fit_percentage,
                "recommendation": recommendation
            }
        }
    )

    try:
        ai_reasoning = generate_ai_reasoning(data, fit_percentage)
    except Exception as e:
        ai_reasoning = f"LLM error: {str(e)}"

    return {
        "fit_percentage": fit_percentage_str,
        "recommendation": recommendation,
        "ai_reasoning": ai_reasoning
    }