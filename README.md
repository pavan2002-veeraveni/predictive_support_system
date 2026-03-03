
# Predictive Support Engine

This is a standalone AI Predictive Support System built using FastAPI.

## Run Locally

1. Install dependencies:
   pip install -r requirements.txt

2. Run server:
   uvicorn main:app --reload --port 8001

3. Open:
   http://localhost:8001/docs

## API Endpoint

POST /predict-fit

Example Input:
{
  "experience": 5,
  "technical_score": 80,
  "communication_score": 75,
  "skill_match": 0.9
}
