"""CLI entry point for Solar Power Generation Prediction."""

from __future__ import annotations

import json
from pathlib import Path

from src.model import SolarPowerPredictor

BASE = Path(__file__).parent


def main() -> None:
    predictor = SolarPowerPredictor(random_state=42, test_size=0.2)
    report, df = predictor.train_and_evaluate(
        BASE / "data" / "solarpowergeneration.csv", BASE / "outputs"
    )
    sample = df.drop(columns=["generated_power_kw"]).iloc[0].to_dict()
    sample_pred = predictor.predict(sample)
    sample_actual = round(float(df["generated_power_kw"].iloc[0]), 2)
    report["sample_row_prediction_kw"] = sample_pred
    report["sample_row_actual_kw"] = sample_actual

    print("=== Solar Power Generation Prediction Report ===")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
