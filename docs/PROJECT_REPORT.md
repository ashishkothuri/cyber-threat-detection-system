# Project Report: Network Activity Monitor

## Abstract
This project demonstrates a lightweight workflow for reviewing structured network activity records with supervised classification and unsupervised anomaly detection. A Streamlit interface accepts a sample or uploaded CSV, validates three numeric/categorical features, and presents model outputs with evaluation summaries.

## Problem statement
Students need a practical way to explore how machine-learning techniques can assist with identifying unusual network activity. The prototype provides a reproducible, inspectable demonstration without claiming to replace operational security tools.

## Objectives
- Build a browser-based dashboard for structured activity records.
- Validate input data before model inference.
- Compare a Random Forest classification signal with an Isolation Forest anomaly signal.
- Display held-out evaluation metrics and export row-level results.
- Keep optional packet metadata capture separate from the dashboard.

## Method
The model uses bytes transferred, failed login count and access level. The labelled dataset is split with stratification and a fixed random seed. A Random Forest is evaluated on the held-out partition. An Isolation Forest is trained on normal training rows. The interface presents these results independently.

## Implementation
The application is written in Python using Streamlit, pandas and scikit-learn. The model pipeline and validation logic are separated from the UI. Scapy is used only by the optional packet metadata capture helper.

## Testing
Automated unit tests cover feature validation, model training and inference. A GitHub Actions workflow runs the test suite on pushes and pull requests. See the repository Actions tab for the latest run.

## Results and interpretation
The included dataset has only 50 illustrative records. Any metrics calculated from it describe this small demonstration split only; they must not be interpreted as real-world detection performance. Classification and anomaly results can disagree because they answer different questions.

## Limitations and future work
- Replace the illustrative data with a representative, independently labelled dataset.
- Add temporal and flow-level features and evaluate with time-aware validation.
- Add calibration, threshold selection and false-positive analysis.
- Map authorised packet-capture metadata into a documented feature pipeline.
- Add authentication and deployment controls before exposing the app publicly.

## Conclusion
The prototype demonstrates a complete educational path from CSV validation to model training, evaluation, inference and result export. It is a learning project, not a production intrusion detection system.
