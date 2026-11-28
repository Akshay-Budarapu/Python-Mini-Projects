"""CLI entry point for the Crop Recommendation System."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.model import CropRecommender

BASE = Path(__file__).parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Crop Recommendation System")
    parser.add_argument("--N", type=float, default=25.0, help="Nitrogen content")
    parser.add_argument("--P", type=float, default=25.0, help="Phosphorus content")
    parser.add_argument("--K", type=float, default=25.0, help="Potassium content")
    parser.add_argument("--temperature", type=float, default=25.0, help="Temperature (C)")
    parser.add_argument("--humidity", type=float, default=90.0, help="Relative humidity (%)")
    parser.add_argument("--ph", type=float, default=6.5, help="Soil pH (0-14)")
    parser.add_argument("--rainfall", type=float, default=250.0, help="Rainfall (mm)")
    args = parser.parse_args()

    recommender = CropRecommender(random_state=42, test_size=0.2)
    report = recommender.train_and_evaluate(
        BASE / "data" / "Crop_recommendation.csv", BASE / "outputs"
    )
    recommended = recommender.recommend(
        args.N, args.P, args.K, args.temperature, args.humidity, args.ph, args.rainfall
    )
    report["sample_recommendation"] = {
        "inputs": vars(args),
        "recommended_crop": recommended,
    }
    print("=== Crop Recommendation System Report ===")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
