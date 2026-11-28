"""Unit tests for Crop Recommendation System."""

from pathlib import Path
import tempfile
import unittest

from src.model import CropRecommender

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "Crop_recommendation.csv"


class TestCropRecommender(unittest.TestCase):
    def test_train_evaluate_and_recommend(self) -> None:
        rec = CropRecommender(random_state=42, test_size=0.2)
        with tempfile.TemporaryDirectory() as tmp:
            report = rec.train_and_evaluate(DATA_PATH, Path(tmp))
            self.assertEqual(report["rows"], 2200)
            self.assertEqual(report["num_classes"], 22)
            self.assertGreater(report["metrics"]["accuracy"], 0.90)
            crop = rec.recommend(90, 42, 43, 20.8, 82.0, 6.5, 203.0)
            self.assertIsInstance(crop, str)
            self.assertTrue(len(crop) > 0)

    def test_invalid_ph_raises(self) -> None:
        rec = CropRecommender()
        with tempfile.TemporaryDirectory() as tmp:
            rec.train_and_evaluate(DATA_PATH, Path(tmp))
            with self.assertRaises(ValueError):
                rec.recommend(50, 50, 50, 25, 70, 18.0, 100)


if __name__ == "__main__":
    unittest.main()
