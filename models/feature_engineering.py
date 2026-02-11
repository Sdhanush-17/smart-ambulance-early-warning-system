import pandas as pd

df = pd.read_csv("data/clean_vitals.csv")

window = 20

features = df.groupby("patient_id").rolling(window).agg({
    "hr": ["mean", "std"],
    "spo2": ["mean", "std"],
    "bp_sys": ["mean", "std"],
    "motion": ["mean"]
})

features.columns = ["_".join(col) for col in features.columns]

features = features.dropna().reset_index()

features.to_csv("data/features.csv", index=False)

print("Features ready!")
