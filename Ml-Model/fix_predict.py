with open("predict.py", "r") as f:
    text = f.read()

# Replace prediction check
text = text.replace(
    '        "probability": round(float(probability), 4),\n        "risk_level": "High" if prediction == 1 else "Low"',
    '        "probability": round(float(model.predict_proba(scaled_input)[0][0]), 4),\n        "risk_level": "High" if prediction == 0 else "Low"'
)

with open("predict.py", "w") as f:
    f.write(text)
