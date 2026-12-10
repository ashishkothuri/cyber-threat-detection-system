# Network Activity Monitor

A Python and Streamlit project for exploring structured network activity records with two complementary machine-learning methods:

- **Random Forest** estimates whether a record resembles labelled threat examples.
- **Isolation Forest** flags records that differ from the normal training records.

This is an educational prototype, not a production intrusion detection system.

## Features
- Streamlit dashboard with sample-data and CSV-upload workflows.
- Input validation for transferred bytes, failed login count and access level.
- Reproducible, stratified train/test split.
- Held-out classification metrics, report and confusion matrix.
- Separate anomaly detection result.
- Rule-based indicators to help interpret selected record attributes.
- Single-record check form and CSV export.
- Optional Scapy packet metadata capture helper.

## Repository layout
```text
cyber-threat-detection-system/
├── app.py
├── model.py
├── dataset.csv
├── capture.py
├── utils.py
├── requirements.txt
├── requirements-optional.txt
├── tests/
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DATASET_CARD.md
│   └── PROJECT_REPORT.md
└── .github/workflows/tests.yml
```

## Requirements
- Python 3.10 or later
- pip
- Scapy is optional and only needed for packet capture.

## Run the dashboard
```bash
git clone https://github.com/ashishkothuri/cyber-threat-detection-system.git
cd cyber-threat-detection-system
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install core dependencies and launch:
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```
Open the local URL printed by Streamlit, usually http://localhost:8501.

## Optional packet capture
Install the optional dependency set:
```bash
python -m pip install -r requirements-optional.txt
python capture.py
```
Capture is bounded by packet count and timeout. It may require administrator/root privileges. Use it only on a network you own or are explicitly authorised to monitor. The helper extracts limited metadata; it does not inspect payloads, decrypt traffic or automatically feed captures into the dashboard model.

## CSV input format
The dashboard requires:
| Column | Description |
|---|---|
| `bytes` | Non-negative transferred byte count |
| `failed_logins` | Non-negative failed login count |
| `access_level` | `user`, `admin`, `root`, or numeric 0, 1, 2 |

The included labelled training file also has `timestamp`, `source_ip`, `dest_ip` and `label`. Labels are 0 (normal) and 1 (threat). Uploaded inference files do not need a label.

## How the models work
1. Validate and encode the three model features.
2. Split labelled data into training and test sets with stratification and a fixed seed.
3. Fit a Random Forest on the training partition and evaluate on held-out rows.
4. Fit an Isolation Forest using only normal rows in the training partition.
5. Display both outputs independently for each input record.

A classifier prediction and anomaly flag are different signals and may disagree. The rule-based reason field is a transparent threshold aid, not a model explanation or proof of malicious activity.

## Tests
Run:
```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```
GitHub Actions runs the unit tests on pushes and pull requests.

## Documentation
- [Architecture](docs/ARCHITECTURE.md)
- [Dataset card](docs/DATASET_CARD.md)
- [Project report](docs/PROJECT_REPORT.md)

## Limitations
- The included dataset has only 50 illustrative rows; it is not representative operational traffic.
- Metrics from this sample must not be presented as production performance.
- Only three features are used; the app does not analyse full flows or packet payloads.
- A suspicious result is an indicator for review, not proof of an attack.
- The app does not block traffic, quarantine hosts or replace a security operations platform.

## Technology
Python, Streamlit, pandas, scikit-learn and optional Scapy.
