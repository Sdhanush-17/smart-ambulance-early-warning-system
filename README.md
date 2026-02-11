Smart Ambulance Early Warning System


Production-style machine learning pipeline for early detection of patient deterioration in smart ambulance environments.

1. Overview

This project implements an end-to-end machine learning pipeline designed to identify early signs of physiological deterioration during ambulance transport. The focus is not just on detecting extreme threshold breaches, but on capturing subtle trends that may indicate a patient is becoming unstable.

Ambulance environments are inherently noisy — vehicle motion, sensor displacement, and temporary signal loss can all distort vitals. Because of this, artifact handling was treated as a first-class problem rather than an afterthought.

The final system simulates patient telemetry, cleans motion-induced artifacts, extracts rolling statistical features, detects anomalies using an unsupervised model, and exposes predictions through a FastAPI service.


2. Design Goals

While building the system, the following priorities guided implementation decisions:

* Keep the model interpretable
* Reduce false alerts without suppressing meaningful risk
* Structure the pipeline in a way that could realistically be deployed


3. Pipeline Architecture

Synthetic Data → Artifact Filtering → Feature Engineering → Anomaly Detection → Risk Scoring → API Deployment

Each stage is intentionally separated to show the flow structure of the system.

4. Data Simulation

Since real ambulance telemetry is not publicly available, realistic synthetic time-series data was generated for multiple patients.

Each patient timeline contains three behavioral phases:

a) Normal Transport:
Stable vitals with small physiological variance.

b) Gradual Distress:
Heart rate trends upward, oxygen saturation declines, and blood pressure becomes less stable. The deterioration is progressive rather than instantaneous to reflect realistic medical scenarios.

c) Sensor Artifacts:
Short-lived abnormalities introduced during high-motion intervals to mimic probe displacement and vibration effects.


5. Artifact Handling Strategy

Before training any model, explicit rules were applied to prevent corrupted signals from being interpreted as medical risk.

Examples include:

* Oxygen drops occurring simultaneously with strong motion
* Sudden heart rate jumps inconsistent with physiological behavior
* Short missing segments in blood pressure readings

Filtering these patterns significantly stabilized downstream anomaly detection.

6. Feature Engineering

Rather than feeding raw signals into the model, rolling windows were used to compute short-term statistics such as mean and standard deviation.

This allows the system to detect trajectory changes, not just isolated spikes.

For example:

* A steadily rising heart rate is more concerning than a single elevated reading.
* Increasing variability can signal physiological stress.


7. Anomaly Detection Approach

Model Used: Isolation Forest

The choice was deliberate:

Given the operational setting, reliability was prioritized.

8. Risk Scoring Logic

Model predictions alone are rarely sufficient in medical workflows, so a lightweight triage-style risk score was layered on top.

The score incorporates:

* Heart rate elevation
* Oxygen desaturation
* Blood pressure variability
* Motion-adjusted confidence

Alerts are triggered only when abnormal signals persist, helping reduce alarm fatigue for paramedics.

9. Evaluation Philosophy

Because the dataset is synthetic, the goal was not to chase perfect metrics but to understand system behavior under stress scenarios.

The following were monitored:

* Precision
* Recall
* False alert rate
* Alert responsiveness

In an ambulance context, the cost of missing deterioration is far greater than issuing an occasional unnecessary alert. The system therefore leans slightly toward early warning.

---

10. Observed Failure Modes

1. Motion masking genuine decline
Severe vibration may cause the system to discount legitimate abnormalities.

Future direction: multi-signal correlation and adaptive thresholds.


2. Synthetic-to-real gap
Simulated vitals cannot fully capture real physiological complexity.

Future direction: retraining and calibration using real telemetry before deployment.


11. API Deployment

The trained model is served through FastAPI to simulate real-time inference.

Endpoint

POST `/predict`

Sample Request

{
  "hr": 130,
  "spo2": 88,
  "bp_sys": 150,
  "bp_dia": 95,
  "motion": 0.2
}
```

Sample Response

{
  "anomaly": 1,
  "risk_score": 44.4,
  "confidence": 0.8
}

![Swagger Response](assets/swagger-response.png)

12. Tech Stack

Python
Pandas / NumPy
Scikit-learn
FastAPI
Joblib


13. Running the Project


python data/synthetic_generator.py
python preprocessing/artifact_detection.py
python models/feature_engineering.py
python models/anomaly_model.py

uvicorn api.main:app --reload


Then open:

http://127.0.0.1:8000/docs

14.  Model Explainability
The plot below highlights detected anomalies alongside heart rate and oxygen saturation patterns, enabling easier inspection of why alerts were triggered.

![Explainability](assets/explainability.png)

15. Documentation

- Safety Reflection → SAFETY.md  
- Failure Analysis → FAILURE_ANALYSIS.md  

