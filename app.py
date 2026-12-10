from pathlib import Path

import pandas as pd
import streamlit as st

from model import FEATURE_COLUMNS, LABEL_COLUMN, load_training_data, train_models, predict_records

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "dataset.csv"

st.set_page_config(page_title="Network Activity Monitor", page_icon="🛡️", layout="wide")
st.title("Network Activity Monitor")
st.caption("A machine-learning demonstration for reviewing network activity records.")

@st.cache_data
def read_sample_data():
    return pd.read_csv(DATASET_PATH)

@st.cache_resource
def get_trained_models():
    data = load_training_data(DATASET_PATH)
    return train_models(data)

try:
    sample = read_sample_data()
    models, evaluation = get_trained_models()
except Exception as exc:
    st.error(f"The sample dataset or model could not be loaded: {exc}")
    st.stop()

with st.sidebar:
    st.header("Data source")
    uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
    st.caption("Required columns: bytes, failed_logins, access_level. A label column is optional.")
    st.divider()
    st.subheader("About this demo")
    st.write("The included dataset is a small illustrative sample. Results should not be treated as production security alerts.")

st.subheader("Model evaluation")
a, b, c = st.columns(3)
a.metric("Evaluation records", evaluation["test_records"])
b.metric("Accuracy", f'{evaluation["accuracy"]:.1%}')
c.metric("F1 score", f'{evaluation["f1"]:.1%}')
st.caption("Metrics are calculated on a held-out test split. With only 50 sample rows, these values are indicative, not a reliable estimate of real-world performance.")

with st.expander("Evaluation details"):
    st.write("Classification report")
    st.dataframe(pd.DataFrame(evaluation["report"]).transpose(), use_container_width=True)
    st.write("Confusion matrix")
    st.dataframe(pd.DataFrame(evaluation["confusion_matrix"], index=["Actual normal", "Actual threat"], columns=["Predicted normal", "Predicted threat"]), use_container_width=True)

if uploaded is not None:
    try:
        records = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read the uploaded CSV: {exc}")
        st.stop()
    source_name = uploaded.name
else:
    records = sample.copy()
    source_name = "Included sample dataset"

st.subheader("Activity records")
st.caption(f"Current source: {source_name}")
st.dataframe(records, use_container_width=True, height=240)

try:
    results = predict_records(records, models)
except ValueError as exc:
    st.warning(str(exc))
    st.stop()

st.subheader("Detection results")
total = len(results)
threats = int((results["prediction"] == 1).sum())
anomalies = int((results["anomaly"] == -1).sum())
x, y, z = st.columns(3)
x.metric("Records analysed", total)
y.metric("Classified as threat", threats)
z.metric("Unusual activity", anomalies)

display_columns = [column for column in ["timestamp", "source_ip", "dest_ip", *FEATURE_COLUMNS, "prediction_name", "anomaly_name", "reason"] if column in results.columns]
st.dataframe(results[display_columns], use_container_width=True, height=360)

csv_data = results.to_csv(index=False).encode("utf-8")
st.download_button("Download analysis as CSV", data=csv_data, file_name="network_activity_results.csv", mime="text/csv")

with st.expander("Test a single activity record"):
    with st.form("single_record"):
        left, middle, right = st.columns(3)
        byte_count = left.number_input("Transferred bytes", min_value=0, value=1200, step=100)
        failed_logins = middle.number_input("Failed login attempts", min_value=0, value=0, step=1)
        access_level = right.selectbox("Access level", ["user", "admin", "root"])
        submitted = st.form_submit_button("Check record")
    if submitted:
        one = pd.DataFrame([{"bytes": byte_count, "failed_logins": failed_logins, "access_level": access_level}])
        checked = predict_records(one, models).iloc[0]
        st.write(f"**Classification:** {checked['prediction_name']}")
        st.write(f"**Anomaly check:** {checked['anomaly_name']}")
        st.write(f"**Reason:** {checked['reason']}")

st.divider()
st.caption("This project is an educational prototype. It does not inspect encrypted payloads, block traffic, or replace a monitored security platform. Validate alerts with network and system logs before taking action.")
