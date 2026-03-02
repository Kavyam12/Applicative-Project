import pandas as pd
from models import PatientData
from predict import predict_heart_disease

print("Low risk patient:")
low_risk = {
    "age": 25,
    "sex": 0,
    "cp": 0, # typical angina
    "trestbps": 120,
    "chol": 150,
    "fbs": 0,
    "restecg": 0,
    "thalach": 160, # max heart rate
    "exang": 0,
    "oldpeak": 0.0,
    "slope": 2,
    "ca": 0,
    "thal": 2
}
print(predict_heart_disease(low_risk))

print("High risk patient:")
high_risk = {
    "age": 60,
    "sex": 1,
    "cp": 3,
    "trestbps": 160,
    "chol": 280,
    "fbs": 1,
    "restecg": 2,
    "thalach": 100,
    "exang": 1,
    "oldpeak": 3.0,
    "slope": 0,
    "ca": 3,
    "thal": 3
}
print(predict_heart_disease(high_risk))
