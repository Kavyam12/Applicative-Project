import pandas as pd
from models import PatientData
from predict import predict_heart_disease

print("Low risk patient:")
low_risk = {
    "age": 60,
    "sex": 1,
    "cp": 0, 
    "trestbps": 140,
    "chol": 250,
    "fbs": 1,
    "restecg": 0,
    "thalach": 100, 
    "exang": 1,
    "oldpeak": 3.0,
    "slope": 0,
    "ca": 3,
    "thal": 3
}
print(predict_heart_disease(low_risk))

print("High risk patient:")
high_risk = {
    "age": 40,
    "sex": 0,
    "cp": 3,
    "trestbps": 110,
    "chol": 150,
    "fbs": 0,
    "restecg": 1,
    "thalach": 180,
    "exang": 0,
    "oldpeak": 0.0,
    "slope": 2,
    "ca": 0,
    "thal": 2
}
print(predict_heart_disease(high_risk))
