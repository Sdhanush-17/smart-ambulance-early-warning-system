from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
import pandas as pd

app = FastAPI()

model = joblib.load("models/anomaly.pkl")
feature_cols = joblib.load("models/feature_columns.pkl")


class Vitals(BaseModel):
    hr: float
    spo2: float
    bp_sys: float
    bp_dia: float
    motion: float


@app.post("/predict")
def predict(vitals: Vitals):

    # create dataframe with correct columns
    data = pd.DataFrame([[0]*len(feature_cols)], columns=feature_cols)

    # fill the important ones
    if "hr_mean" in data:
        data["hr_mean"] = vitals.hr
    if "spo2_mean" in data:
        data["spo2_mean"] = vitals.spo2
    if "bp_sys_mean" in data:
        data["bp_sys_mean"] = vitals.bp_sys
    if "motion_mean" in data:
        data["motion_mean"] = vitals.motion

    anomaly = model.predict(data)[0]

    risk = vitals.hr*0.3 + (100-vitals.spo2)*0.4 + vitals.motion*3

    return {
        "anomaly": int(anomaly == -1),
        "risk_score": round(risk,2),
        "confidence": round(1-vitals.motion,2)
    }
