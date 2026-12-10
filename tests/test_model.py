import unittest

import pandas as pd

from model import prepare_features, train_models, predict_records, load_training_data
from pathlib import Path


class ModelTests(unittest.TestCase):
    def test_access_level_encoding(self):
        frame = pd.DataFrame({
            "bytes": [100, 200, 300],
            "failed_logins": [0, 1, 2],
            "access_level": ["user", "admin", "root"],
        })
        prepared = prepare_features(frame)
        self.assertEqual(prepared["access_level"].tolist(), [0.0, 1.0, 2.0])

    def test_missing_feature_is_rejected(self):
        frame = pd.DataFrame({"bytes": [100], "access_level": ["user"]})
        with self.assertRaises(ValueError):
            prepare_features(frame)

    def test_negative_values_are_rejected(self):
        frame = pd.DataFrame({
            "bytes": [-1], "failed_logins": [0], "access_level": ["user"]
        })
        with self.assertRaises(ValueError):
            prepare_features(frame)

    def test_training_and_prediction(self):
        data = load_training_data(Path(__file__).resolve().parents[1] / "dataset.csv")
        models, evaluation = train_models(data)
        self.assertGreater(evaluation["test_records"], 0)
        self.assertIn("accuracy", evaluation)
        records = pd.DataFrame({
            "bytes": [500, 7000],
            "failed_logins": [0, 10],
            "access_level": ["user", "root"],
        })
        result = predict_records(records, models)
        self.assertEqual(len(result), 2)
        self.assertIn("prediction_name", result.columns)
        self.assertIn("anomaly_name", result.columns)
        self.assertIn("reason", result.columns)


if __name__ == "__main__":
    unittest.main()
