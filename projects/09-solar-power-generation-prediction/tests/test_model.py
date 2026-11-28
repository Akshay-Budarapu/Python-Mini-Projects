"""Unit tests for Solar Power Generation Prediction."""

import tempfile
import unittest
from pathlib import Path

from src.model import SolarPowerPredictor

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "solarpowergeneration.csv"


class TestSolarPowerPredictor(unittest.TestCase):
    def test_train_evaluate_and_predict(self) -> None:
        predictor = SolarPowerPredictor(random_state=42, test_size=0.2)
        with tempfile.TemporaryDirectory() as tmp:
            report, df = predictor.train_and_evaluate(DATA_PATH, Path(tmp))
            self.assertEqual(report["rows"], 4213)
            self.assertGreater(report["test_metrics"]["r2"], 0.65)
            self.assertEqual(len(report["charts_generated"]), 3)

            sample = df.drop(columns=["generated_power_kw"]).iloc[0].to_dict()
            pred = predictor.predict(sample)
            self.assertGreaterEqual(pred, 0.0)


if __name__ == "__main__":
    unittest.main()
