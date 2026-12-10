# Network Activity Monitor

A Python and Streamlit project for exploring network activity records with two complementary machine-learning techniques:

- **Random Forest classification** estimates whether a record resembles the labelled threat examples in the training data.
- **Isolation Forest** flags records that differ from the normal training records.

The application is intended for coursework and demonstrations. It is not a production intrusion detection system.

## Features

- Streamlit dashboard with sample-data and CSV-upload workflows.
- Input validation for the three model features: transferred bytes, failed logins and access level.
- Reproducible train/test split with stratification.
- Held-out classification metrics: accuracy, F1 score, classification report and confusion matrix.
- Separate anomaly detection result.
- Human-readable rule-based reasons for common suspicious indicators.
- Single-record check form and CSV export.
- Optional Scapy packet metadata capture helper, kept separate from the dashboard.

## Repository layout

```text
cyber-threat-detection-system/
├── app.py
├── model.py
├── dataset.csv
├── capture.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10 or later
- pip
- Scapy is only needed when using the optional packet-capture helper. Live capture may require elevated operating-system permissions.

## Run the dashboard

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/ashishkothuri/cyber-threat-detection-system.git
cd cyber-threat-detection-system
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies and start Streamlit:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local URL in the terminal, usually http://localhost:8501.

## CSV format

The dashboard requires these columns:

| Column | Description |
|---|---|
| `bytes` | Number of bytes transferred in the observed activity |
| `failed_logins` | Number of failed login attempts |
| `access_level` | `user`, `admin`, `root`, or numeric codes 0, 1, 2 |

The included labelled training file also contains `timestamp`, `source_ip`, `dest_ip` and `label`. The label uses 0 for normal and 1 for threat. Uploaded inference files do not need a label.

## How the models are used

1. The training data is validated and the access-level category is encoded consistently.
2. The data is split into training and test sets using a fixed random seed and stratification.
3. A Random Forest classifier is fitted on the training portion and evaluated on the held-out portion.
4. An Isolation Forest is fitted only on the normal records in the training portion.
5. For each submitted record, the dashboard displays the classifier result and anomaly result separately.

The included CSV contains only 50 illustrative rows. Metrics from such a small, hand-constructed dataset are not representative of real network traffic and should not be presented as production model performance.

## Optional packet metadata capture

The `capture.py` module can collect a limited number of packet metadata records using Scapy:

```bash
python capture.py
```

Run this only on a network you own or are explicitly authorised to monitor. Packet capture may require administrator/root privileges. The helper extracts packet length, transport protocol and source port; it does not inspect payload contents, decrypt traffic or feed captured packets into the dashboard's classifier automatically.

## Limitations

- The sample data is small and illustrative, not a validated operational security dataset.
- The model uses only bytes, failed login count and access level. It does not inspect packet payloads or full network flows.
- A classifier prediction and an anomaly flag are different signals and may disagree.
- A suspicious result is an indicator for review, not proof of an attack.
- This project does not block traffic, quarantine hosts or replace a security operations platform.

## Technology

Python, Streamlit, pandas, scikit-learn and Scapy (optional packet capture).
