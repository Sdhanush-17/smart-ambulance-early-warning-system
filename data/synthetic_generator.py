import numpy as np
import pandas as pd

np.random.seed(42)

SECONDS = 1800  # 30 minutes


def generate_patient(patient_id):

    t = np.arange(SECONDS)

    # Normal vitals
    hr = np.random.normal(75, 5, SECONDS)
    spo2 = np.random.normal(98, 1, SECONDS)
    bp_sys = np.random.normal(120, 8, SECONDS)
    bp_dia = np.random.normal(80, 5, SECONDS)
    motion = np.random.normal(0.1, 0.05, SECONDS)

    # ---- Distress Event ----
    distress_start = np.random.randint(600, 1200)

    for i in range(distress_start, distress_start + 200):
        if i < SECONDS:
            hr[i] += (i - distress_start) * 0.05
            spo2[i] -= (i - distress_start) * 0.02
            bp_sys[i] += np.random.normal(15, 5)

    # ---- Motion Artifact ----
    for _ in range(20):
        idx = np.random.randint(0, SECONDS-5)
        motion[idx:idx+5] += 1
        spo2[idx:idx+5] -= np.random.uniform(5, 8)

    df = pd.DataFrame({
        "patient_id": patient_id,
        "time": t,
        "hr": hr,
        "spo2": spo2,
        "bp_sys": bp_sys,
        "bp_dia": bp_dia,
        "motion": motion,
        "distress_label": ((t >= distress_start) & (t <= distress_start+200)).astype(int)
    })

    return df


patients = [generate_patient(i) for i in range(30)]

final_df = pd.concat(patients)

final_df.to_csv("data/vitals.csv", index=False)

print("Dataset generated!")
