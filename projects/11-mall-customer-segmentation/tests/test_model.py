"""Unit tests for Mall Customer Segmentation."""

import tempfile
import unittest
from pathlib import Path

from src.model import run_segmentation

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Mall_Customers.csv"


class TestMallSegmentation(unittest.TestCase):
    def test_segmentation_pipeline(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            report = run_segmentation(DATA_PATH, Path(tmp), n_clusters=5)
            self.assertEqual(report["rows"], 200)
            self.assertEqual(len(report["cluster_profiles"]), 5)
            self.assertGreater(report["silhouette_score"], 0.30)
            self.assertTrue((Path(tmp) / "segmented_customers.csv").exists())


if __name__ == "__main__":
    unittest.main()
