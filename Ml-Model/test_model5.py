from predict import predict_heart_disease

print("Check High Risk prediction value:")
p2 = {
    "age": 45, "sex": 0, "cp": 2, "thalach": 160, "exang": 0, "oldpeak": 0.5,
    "slope": 2, "ca": 0, "thal": 2, "restecg": 1,
    "chol_diagnosed": 1, "overweight": 1, "exercise_regular": 0, "junk_food": 1,
    "bp_diagnosed": 1, "headaches": 1, "stress": 1,
    "diabetes": 1, "thirst": 1
}
print(predict_heart_disease(p2))
