import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os


def train_model():
    # Dummy historical data (replace with real hiring data)
    data = pd.DataFrame({
        "experience": [2,5,7,1,3,8,6,4],
        "technical_score": [60,85,90,50,70,95,88,76],
        "communication_score": [65,78,80,55,72,85,79,74],
        "skill_match": [0.6,0.9,0.95,0.5,0.7,0.98,0.92,0.85],
        "selected": [0,1,1,0,1,1,1,1]
    })

    X = data[["experience","technical_score","communication_score","skill_match"]]
    y = data["selected"]

    model = RandomForestClassifier()
    model.fit(X, y)

    # 🔥 SAFE ABSOLUTE PATH
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    MODEL_PATH = os.path.join(BASE_DIR, "models", "fit_model.pkl")

    joblib.dump(model, MODEL_PATH)

    print("Model trained and saved at:", MODEL_PATH)