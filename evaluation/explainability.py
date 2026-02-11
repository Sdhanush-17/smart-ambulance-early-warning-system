import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/scored.csv")

# pick any patient for visualization
patient_id = df["patient_id"].iloc[0]
patient = df[df["patient_id"] == patient_id]

plt.figure(figsize=(14,6))

plt.plot(patient["hr_mean"], label="HR Mean")
plt.plot(patient["spo2_mean"], label="SpO2 Mean")


anomalies = patient[patient["anomaly"] == 1]
plt.scatter(anomalies.index, anomalies["hr_mean"], color='red', label="Anomaly")

plt.title("Physiological Trends with Detected Anomalies")
plt.xlabel("Time Window")
plt.ylabel("Feature Value")

plt.legend()
plt.show()
