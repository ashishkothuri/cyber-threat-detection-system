# Architecture

## Runtime flow

1. Streamlit loads the included CSV and caches the parsed sample.
2. The training loader validates the required columns and binary labels.
3. A stratified, fixed-seed split separates training rows from held-out evaluation rows.
4. A Random Forest classifier is trained on the training split.
5. An Isolation Forest pipeline is fitted only to normal rows in the training split.
6. Uploaded or sample records pass through the same feature validation before inference.
7. The dashboard displays classification, anomaly status and a small set of transparent threshold-based indicators.

## Modules

- `app.py`: Streamlit interface, upload handling, evaluation display and CSV export.
- `model.py`: feature validation, training, evaluation, inference and explanation rules.
- `dataset.csv`: small illustrative labelled dataset.
- `capture.py`: optional bounded Scapy capture entry point.
- `utils.py`: packet metadata extraction.
- `tests/`: model validation and prediction tests.

## Feature contract

| Feature | Accepted values |
|---|---|
| bytes | Non-negative number |
| failed_logins | Non-negative number |
| access_level | user=0, admin=1, root=2 (or numeric 0, 1, 2) |

The classifier's output and the anomaly detector's output are intentionally shown as separate signals. The threshold-based reason text is an explanation aid, not a model explanation or proof of malicious activity.

## Security and operational boundaries

The application analyses records supplied by the user. It does not monitor interfaces automatically, block traffic, identify an attacker, or inspect encrypted payloads. The packet capture helper is opt-in and must only be used on authorised networks. Captured packet fields are not currently mapped into the dashboard's three-feature model automatically.
