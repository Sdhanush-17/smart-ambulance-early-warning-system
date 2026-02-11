import pandas as pd

df = pd.read_csv("data/vitals.csv")

df["artifact"] = 0

# Motion correlated SpO2 drop
df.loc[(df.motion > 0.8) & (df.spo2 < 92), "artifact"] = 1

# Sudden HR spike
df["hr_diff"] = df.hr.diff().abs()
df.loc[(df.hr_diff > 25) & (df.motion > 0.8), "artifact"] = 1

# Clean signals
clean_df = df[df.artifact == 0]

clean_df.to_csv("data/clean_vitals.csv", index=False)

print("Artifacts handled!")
