import pandas as pd

df = pd.read_csv("data/scored.csv")

df["risk_score"] = (
    df["hr_mean"] * 0.3 +
    (100 - df["spo2_mean"]) * 0.4 +
    df["bp_sys_std"] * 0.2 +
    df["motion_mean"] * 10 * 0.1
)

df["confidence"] = 1 - df["motion_mean"]

df.to_csv("data/final_scores.csv", index=False)

print("Risk scoring complete!")
