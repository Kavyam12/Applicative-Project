from predict import predict_heart_disease

print("Layperson Low Risk (Target 1 is usually sick, but in this dataset 1 means 'have heart disease' or 'more chance', let's check):")
p1 = {
    # Characteristics typical of target 0 (the 'healthy' mean):
    "age": 60, "sex": 1, "cp": 0, "thalach": 130, "exang": 1, "oldpeak": 2.0,
    "slope": 1, "ca": 2, "thal": 3, "restecg": 0,
    "chol_diagnosed": 0, "overweight": 0, "exercise_regular": 1, "junk_food": 0,
    "bp_diagnosed": 0, "headaches": 0, "stress": 0,
    "diabetes": 0, "thirst": 0
}
print(predict_heart_disease(p1))

print("Layperson High Risk (Characteristics typical of target 1):")
p2 = {
    "age": 45, "sex": 0, "cp": 2, "thalach": 160, "exang": 0, "oldpeak": 0.5,
    "slope": 2, "ca": 0, "thal": 2, "restecg": 1,
    "chol_diagnosed": 1, "overweight": 1, "exercise_regular": 0, "junk_food": 1,
    "bp_diagnosed": 1, "headaches": 1, "stress": 1,
    "diabetes": 1, "thirst": 1
}
print(predict_heart_disease(p2))

