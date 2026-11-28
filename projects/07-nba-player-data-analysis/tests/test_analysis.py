"""Unit tests for NBA Player Data Analysis."""

import tempfile
import unittest
from pathlib import Path

from src.analysis import clean_nba_data, load_nba_data, run_pipeline

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "nba.csv"


class TestNBAAnalysis(unittest.TestCase):
    def test_load_and_clean(self) -> None:
        df = load_nba_data(DATA_PATH)
        self.assertEqual(df.shape, (458, 9))
        cleaned, summary = clean_nba_data(df)
        self.assertEqual(summary["cleaned_rows"], 457)
        self.assertEqual(summary["remaining_missing_cells"], 0)
        self.assertFalse(cleaned["Salary"].isnull().any())

    def test_pipeline_creates_charts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            summary = run_pipeline(DATA_PATH, Path(tmp))
            self.assertEqual(len(summary["charts_generated"]), 3)
            for chart_name in summary["charts_generated"]:
                self.assertTrue((Path(tmp) / chart_name).exists())


if __name__ == "__main__":
    unittest.main()
