from predict import predict_heart_disease

print("TRUE Layperson High Risk (Old, male, sever angina=0, high BP, high chol):")
p_high = {
    "age": 70, "sex": 1, "cp": 0, "trestbps": 160, "chol": 300,
    "fbs": 1, "restecg": 2, "thalach": 100, "exang": 1, "oldpeak": 3.0,
    "slope": 0, "ca": 4, "thal": 3
}
print(predict_heart_disease(p_high))

print("TRUE Layperson Low Risk (Young, female, no angina=3, low BP, low chol):")
p_low = {
    "age": 30, "sex": 0, "cp": 3, "trestbps": 110, "chol": 150,
    "fbs": 0, "restecg": 0, "thalach": 180, "exang": 0, "oldpeak": 0.0,
    "slope": 2, "ca": 0, "thal": 2
}
print(predict_heart_disease(p_low))
