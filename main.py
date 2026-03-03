from app.core.logging_config import setup_logging

from fastapi import FastAPI
from app.api.prediction_api import router as prediction_router

setup_logging()

app = FastAPI(title="Predictive Support Engine")

app.include_router(prediction_router)

@app.get("/")
def root():
    return {"message": "Predictive Support Engine Running"}
