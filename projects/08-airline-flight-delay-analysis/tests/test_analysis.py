"""Unit tests for Airline Flight Delay Analysis."""

import tempfile
import unittest
from pathlib import Path

from src.analysis import compute_summary, load_airlines_data, run_pipeline

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "airlines.csv"


class TestAirlineAnalysis(unittest.TestCase):
    def test_load_and_summary(self) -> None:
        df = load_airlines_data(DATA_PATH)
        self.assertIn("Airport_Code", df.columns)
        summary = compute_summary(df)
        self.assertEqual(summary["rows"], 4408)
        self.assertEqual(summary["missing_values"], 0)
        self.assertGreater(summary["unique_airports"], 20)

    def test_pipeline_generates_charts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            summary = run_pipeline(DATA_PATH, Path(tmp))
            self.assertEqual(len(summary["charts_generated"]), 3)


if __name__ == "__main__":
    unittest.main()
