"""Training and inference helpers for the network activity demo."""

from pathlib import Path

import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

FEATURE_COLUMNS = ["bytes", "failed_logins", "access_level"]
LABEL_COLUMN = "label"
ACCESS_LEVELS = {"user": 0, "admin": 1, "root": 2}


def prepare_features(frame):
    """Return a validated numeric feature frame in the model's expected order."""
    missing = [column for column in FEATURE_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))

    features = frame[FEATURE_COLUMNS].copy()
    features["access_level"] = features["access_level"].replace(ACCESS_LEVELS)
    for column in FEATURE_COLUMNS:
        features[column] = pd.to_numeric(features[column], errors="coerce")

    if features.isna().any().any():
        raise ValueError("Feature columns contain empty or unsupported values. Access level must be user, admin, root, or its numeric code.")
    if (features[["bytes", "failed_logins"]] < 0).any().any():
        raise ValueError("Bytes and failed login counts cannot be negative.")
    if not features["access_level"].isin([0, 1, 2]).all():
        raise ValueError("Access level must be user, admin or root.")
    return features.astype(float)


def load_training_data(path):
    """Load and validate the labelled training dataset."""
    data = pd.read_csv(Path(path))
    if LABEL_COLUMN not in data.columns:
        raise ValueError("Training dataset must contain a label column.")
    features = prepare_features(data)
    labels = pd.to_numeric(data[LABEL_COLUMN], errors="coerce")
    if labels.isna().any() or not set(labels.unique()).issubset({0, 1}):
        raise ValueError("Labels must contain only 0 (normal) and 1 (threat).")
    if labels.nunique() != 2 or labels.value_counts().min() < 2:
        raise ValueError("The training dataset needs at least two examples of each class.")
    return features.assign(label=labels.astype(int))


def train_models(data):
    """Train on one split and report classification results on unseen rows."""
    x = prepare_features(data)
    y = data[LABEL_COLUMN].astype(int)
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.25, random_state=42, stratify=y
    )

    classifier = RandomForestClassifier(
        n_estimators=200,
        max_depth=5,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42,
    )
    classifier.fit(x_train, y_train)

    predicted = classifier.predict(x_test)
    report = classification_report(
        y_test, predicted, labels=[0, 1],
        target_names=["normal", "threat"], output_dict=True, zero_division=0
    )
    evaluation = {
        "test_records": len(y_test),
        "accuracy": accuracy_score(y_test, predicted),
        "f1": f1_score(y_test, predicted, zero_division=0),
        "report": report,
        "confusion_matrix": confusion_matrix(y_test, predicted, labels=[0, 1]).tolist(),
    }

    normal_training_rows = x_train.loc[y_train == 0]
    anomaly_detector = Pipeline([
        ("scale", StandardScaler()),
        ("detector", IsolationForest(
            n_estimators=150, contamination="auto", random_state=42
        )),
    ])
    anomaly_detector.fit(normal_training_rows)

    return {"classifier": classifier, "anomaly_detector": anomaly_detector}, evaluation


def explain_record(row):
    reasons = []
    if row["failed_logins"] >= 5:
        reasons.append("repeated failed login attempts")
    if row["bytes"] >= 4000:
        reasons.append("high data transfer volume")
    if row["access_level"] == 2:
        reasons.append("root-level access")
    return "; ".join(reasons) if reasons else "no configured threshold was exceeded"


def predict_records(records, models):
    """Classify rows and add a separate anomaly-detector result."""
    features = prepare_features(records)
    result = records.copy().reset_index(drop=True)
    predictions = models["classifier"].predict(features)
    anomaly_values = models["anomaly_detector"].predict(features)

    result["prediction"] = predictions.astype(int)
    result["prediction_name"] = result["prediction"].map({0: "Normal", 1: "Threat"})
    result["anomaly"] = anomaly_values.astype(int)
    result["anomaly_name"] = result["anomaly"].map({1: "Within learned normal range", -1: "Unusual pattern"})
    result["reason"] = features.apply(explain_record, axis=1).values
    return result
