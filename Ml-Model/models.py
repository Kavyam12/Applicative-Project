from pydantic import BaseModel




from typing import Optional


from pydantic import BaseModel
from typing import Optional


class PatientData(BaseModel):
    # Required direct clinical inputs
    age: int
    sex: int
    cp: int
    thalach: float
    exang: int
    oldpeak: float
    slope: int
    ca: int
    thal: int
    restecg: int

    # Optional (can be auto-mapped if not provided)
    trestbps: Optional[float] = None
    chol: Optional[float] = None
    fbs: Optional[int] = None

    # Lifestyle fields ONLY for mapping
    chol_diagnosed: Optional[int] = 0
    overweight: Optional[int] = 0
    exercise_regular: Optional[int] = 1
    junk_food: Optional[int] = 0

    bp_diagnosed: Optional[int] = 0
    headaches: Optional[int] = 0
    stress: Optional[int] = 0

    diabetes: Optional[int] = 0
    thirst: Optional[int] = 0
   

class PredictionResponse(BaseModel):
    prediction: int
    probability: float
    risk_level: str
