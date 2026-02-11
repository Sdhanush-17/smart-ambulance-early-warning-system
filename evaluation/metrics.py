import pandas as pd
from sklearn.metrics import precision_score, recall_score

df = pd.read_csv("data/final_scores.csv")

# Merge distress labels back
labels = pd.read_csv("data/vitals.csv")[["time","patient_id","distress_label"]]

df = df.merge(labels, on=["time","patient_id"])

precision = precision_score(df["distress_label"], df["anomaly"])
recall = recall_score(df["distress_label"], df["anomaly"])

false_alert_rate = df["anomaly"].sum() / len(df)

print("Precision:", precision)
print("Recall:", recall)
print("False Alert Rate:", false_alert_rate)
