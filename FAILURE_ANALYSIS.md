Failure Analysis

Building anomaly detection for a safety-critical environment requires anticipating how the system might behave under real-world conditions.

1. Motion Masking True Physiological Deterioration

Failure Scenario:
The artifact filtering logic assumes that sudden signal deviations during high vehicle motion are likely caused by sensor displacement. However, it is possible for genuine physiological decline to occur while the ambulance is in motion.

If the system suppresses these readings as artifacts, a true deterioration event could be missed.

Potential Mitigations:

* Require confirmation across multiple vitals before discarding anomalies
* Allow clinicians to view raw signals alongside filtered outputs

2. Synthetic-to-Real Distribution Gap

Failure Scenario:
The model is trained on simulated physiological data. While the generator attempts to mimic realistic trends, real patients exhibit significantly more variability due to age, medical history, medications, and underlying conditions.

Model behavior may shift when exposed to real telemetry.
Potential Mitigations:

* Retrain using real ambulance telemetry
* The system should be treated as adaptive rather than static.

3. Over-Sensitive Anomaly Detection

Failure Scenario:
Isolation-based models may flag statistically unusual patterns that are not clinically meaningful. This could increase alert frequency and contribute to alarm fatigue.

Over time, excessive alerts risk being ignored by clinicians.

Potential Mitigations:

* Implement tiered risk levels instead of binary alarms
* Incorporate clinician feedback into threshold tuning

4. Closing Reflection

Designing ML systems for emergency healthcare requires assuming that failures will occur, reducing their impact.

Rather than optimization, this project prioritized:

* Transparent preprocessing
* Conservative alert behavior
* Confidence-aware predictions
* Reproducible pipelines