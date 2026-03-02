from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import PatientData, PredictionResponse
from predict import predict_heart_disease

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In development, allow all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict", response_model=PredictionResponse)
def predict(data: PatientData):
    return predict_heart_disease(data.model_dump())
