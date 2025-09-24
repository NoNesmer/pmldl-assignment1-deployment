# code/deployment/api/main.py
from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
from pathlib import Path
from typing import List
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Wine Quality Model API", version="1.0")

# Allow web app container to call us (compose network)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in prod, restrict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MODEL_FILE = Path("/app/models/model.joblib")  # will be mounted/copied in Docker
bundle = joblib.load(MODEL_FILE)
model = bundle["model"]
feature_names = bundle["feature_names"]

class PredictRequest(BaseModel):
    # Use dynamic fields so client can send a dict of {"feature": value}
    # but we’ll accept both dict OR list in a simple way:
    values: List[float] = Field(..., description="Feature values in order of feature_names")
    # Optional: expose the feature order for the front-end
class PredictResponse(BaseModel):
    prediction: float
    feature_order: List[str]

@app.get("/")
def health():
    return {"status": "ok", "feature_order": feature_names}

@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    # Ensure correct ordering
    X = [req.values]  # 2D
    pred = float(model.predict(X)[0])
    return {"prediction": pred, "feature_order": feature_names}