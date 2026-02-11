import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("data/features.csv")

X = df.drop(["patient_id"], axis=1)
joblib.dump(list(X.columns), "models/feature_columns.pkl")


model = IsolationForest(
    n_estimators=150,
    contamination=0.03,
    random_state=42
)

model.fit(X)

joblib.dump(model, "models/anomaly.pkl")

df["anomaly"] = model.predict(X)
df["anomaly"] = df["anomaly"].apply(lambda x: 1 if x == -1 else 0)

df.to_csv("data/scored.csv", index=False)

print("Model trained!")
