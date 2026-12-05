
from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# Load production model
try:
    model = joblib.load("models/production_model.pkl")
    features = joblib.load("models/features.pkl")
except Exception as e:
    model = None
    features = []

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": model is not None}
