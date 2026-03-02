# import pandas as pd
# import pickle

# # Load trained model and scaler
# with open("model.pkl", "rb") as f:
#     eclf = pickle.load(f)

# with open("scaler.pkl", "rb") as f:
#     scaler = pickle.load(f)

# # ================= FEATURE ENGINEERING HELPERS ================= #

# def map_cholesterol():
#     print("\nYou don't know your cholesterol value.")
#     print("Answer a few lifestyle questions:")

#     diagnosed = int(input("Diagnosed with high cholesterol? (1=Yes, 0=No): "))
#     overweight = int(input("Are you overweight? (1=Yes, 0=No): "))
#     exercise = int(input("Do you exercise regularly? (1=Yes, 0=No): "))
#     junk = int(input("Do you eat fried/processed food frequently? (1=Yes, 0=No): "))

#     score = diagnosed + overweight + (1 - exercise) + junk

#     if score <= 1:
#         return 180
#     elif score == 2:
#         return 220
#     else:
#         return 260


# def map_blood_pressure():
#     print("\nYou don't know your blood pressure value.")
#     diagnosed = int(input("Diagnosed with hypertension? (1=Yes, 0=No): "))
#     headaches = int(input("Frequent headaches/dizziness? (1=Yes, 0=No): "))
#     stress = int(input("High stress lifestyle? (1=Yes, 0=No): "))

#     score = diagnosed + headaches + stress

#     if score <= 1:
#         return 115
#     elif score == 2:
#         return 135
#     else:
#         return 150


# def map_blood_sugar():
#     print("\nYou don't know your blood sugar value.")
#     diabetes = int(input("Diagnosed with diabetes? (1=Yes, 0=No): "))
#     thirst = int(input("Frequent thirst/urination? (1=Yes, 0=No): "))

#     score = diabetes + thirst

#     return 1 if score >= 1 else 0


# # ================= USER INPUT ================= #

# def get_user_input():
#     print("\n" + "="*40)
#     print("      HEART DISEASE PREDICTION SYSTEM      ")
#     print("="*40)

#     try:
#         age = float(input("Age: "))
#         sex = float(input("Sex (1 = Male, 0 = Female): "))
#         cp = float(input("Chest Pain Type (0-3): "))

#         # Blood Pressure
#         know_bp = input("Do you know your resting blood pressure? (yes/no): ").lower()
#         if know_bp == "yes":
#             trestbps = float(input("Resting Blood Pressure (mm Hg): "))
#         else:
#             trestbps = map_blood_pressure()

#         # Cholesterol
#         know_chol = input("Do you know your cholesterol value? (yes/no): ").lower()
#         if know_chol == "yes":
#             chol = float(input("Serum Cholesterol (mg/dl): "))
#         else:
#             chol = map_cholesterol()

#         # Blood Sugar
#         know_sugar = input("Do you know your fasting blood sugar result? (yes/no): ").lower()
#         if know_sugar == "yes":
#             fbs = float(input("Fasting Blood Sugar > 120 mg/dl (1=True, 0=False): "))
#         else:
#             fbs = map_blood_sugar()

#         restecg = float(input("Resting ECG Results (0-2) [Optional, press 0 if unknown]: ") or 0)
#         thalach = float(input("Maximum Heart Rate Achieved: "))
#         exang = float(input("Chest pain during exercise (1=Yes, 0=No): "))
#         oldpeak = float(input("Heart signal line on ECG after Exercise: "))
#         slope = float(input("Heart Recovery Pattern after exercise (0-2): "))
#         ca = float(input("Number of clear heart blood vessels in X-ray dye test (0 if unknown): ") or 0)
#         thal = float(input("Blood oxygen problem type (0=Normal,1=Fixed,2=Reversible): "))

#         user_data = pd.DataFrame([[
#             age, sex, cp, trestbps, chol, fbs,
#             restecg, thalach, exang, oldpeak,
#             slope, ca, thal
#         ]], columns=[
#             'age', 'sex', 'cp', 'trestbps', 'chol',
#             'fbs', 'restecg', 'thalach', 'exang',
#             'oldpeak', 'slope', 'ca', 'thal'
#         ])

#         return user_data

#     except ValueError:
#         print("\nInvalid input! Please enter numeric values.")
#         return None


# # ================= PREDICTION ================= #

# def predict_heart_disease():
#     while True:
#         user_input = get_user_input()

#         if user_input is not None:
#             user_input_scaled = scaler.transform(user_input)

#             prediction = eclf.predict(user_input_scaled)[0]
#             probability = eclf.predict_proba(user_input_scaled)[0][1]

#             print("\n" + "-"*30)
#             print("       PREDICTION RESULT       ")
#             print("-"*30)

#             if prediction == 1:
#                 print(f"⚠️ HIGH RISK of Heart Disease")
#             else:
#                 print(f"✅ LOW RISK of Heart Disease")

#             print(f"📊 Probability: {probability*100:.2f}%")
#             print("-"*30)

#         cont = input("\nCheck another patient? (yes/no): ").lower()
#         if cont != "yes":
#             print("\nExiting system.")
#             break

# if __name__ == "__main__":
#     predict_heart_disease()

import pandas as pd
import pickle


# Load trained model and scaler
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)


# ================= FEATURE ENGINEERING HELPERS ================= #

def map_cholesterol(data: dict):
    if "chol" in data and data["chol"] is not None:
        return data["chol"]

    score = (
        data.get("chol_diagnosed", 0)
        + data.get("overweight", 0)
        + (1 - data.get("exercise_regular", 1))
        + data.get("junk_food", 0)
    )

    if score <= 1:
        return 180
    elif score == 2:
        return 220
    else:
        return 260


def map_blood_pressure(data: dict):
    if "trestbps" in data and data["trestbps"] is not None:
        return data["trestbps"]

    score = (
        data.get("bp_diagnosed", 0)
        + data.get("headaches", 0)
        + data.get("stress", 0)
    )

    if score <= 1:
        return 115
    elif score == 2:
        return 135
    else:
        return 150


def map_blood_sugar(data: dict):
    if "fbs" in data and data["fbs"] is not None:
        return data["fbs"]

    score = data.get("diabetes", 0) + data.get("thirst", 0)
    return 1 if score >= 1 else 0


# ================= CORE PREDICTION FUNCTION ================= #

def predict_heart_disease(payload: dict):
    """
    Accepts JSON-like dictionary and returns prediction response dictionary.
    Designed for FastAPI / frontend integration.
    """

    chol = map_cholesterol(payload)
    trestbps = map_blood_pressure(payload)
    fbs = map_blood_sugar(payload)

    input_df = pd.DataFrame([[
        payload["age"],
        payload["sex"],
        payload["cp"],
        trestbps,
        chol,
        fbs,
        payload.get("restecg", 0),
        payload["thalach"],
        payload["exang"],
        payload["oldpeak"],
        payload["slope"],
        payload.get("ca", 0),
        payload["thal"]
    ]], columns=[
        'age', 'sex', 'cp', 'trestbps', 'chol',
        'fbs', 'restecg', 'thalach', 'exang',
        'oldpeak', 'slope', 'ca', 'thal'
    ])

    scaled_input = scaler.transform(input_df)

    prediction = model.predict(scaled_input)[0]
    probability = model.predict_proba(scaled_input)[0][1]

    return {
        "prediction": int(prediction),
        "probability": round(float(model.predict_proba(scaled_input)[0][0]), 4),
        "risk_level": "High" if prediction == 0 else "Low"
    }