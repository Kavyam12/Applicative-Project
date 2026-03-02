from predict import predict_heart_disease

print("Layperson Low Risk:")
p1 = {
    "age": 30, "sex": 1, "cp": 0, "thalach": 80, "exang": 0, "oldpeak": 0.0,
    "slope": 0, "ca": 0, "thal": 0, "restecg": 0,
    "chol_diagnosed": 0, "overweight": 0, "exercise_regular": 1, "junk_food": 0,
    "bp_diagnosed": 0, "headaches": 0, "stress": 0,
    "diabetes": 0, "thirst": 0
}
print(predict_heart_disease(p1))

print("Layperson High Risk:")
p2 = {
    "age": 60, "sex": 1, "cp": 3, "thalach": 160, "exang": 1, "oldpeak": 2.5,
    "slope": 2, "ca": 2, "thal": 3, "restecg": 1,
    "chol_diagnosed": 1, "overweight": 1, "exercise_regular": 0, "junk_food": 1,
    "bp_diagnosed": 1, "headaches": 1, "stress": 1,
    "diabetes": 1, "thirst": 1
}
print(predict_heart_disease(p2))
