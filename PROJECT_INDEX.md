# Project Index & Source Traceability Map

This index connects every extracted portfolio project in `projects/` back to its exact origin inside `learning-archive/`.

| # | Project Folder | Category | Original Source File(s) & Cells | Dataset / Assets | Entry Point | Test Suite |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 01 | `projects/01-oop-banking-system` | A: Standalone App | `original-scripts/bank.py`, `original-notebooks/Oops.ipynb` (Cells 2–12), `basic.ipynb` (Cell 65 PIN lockout) | None | `main.py` (`--demo` / CLI) | `tests/test_bank.py` |
| 02 | `projects/02-cli-file-manager` | A: Standalone App | `original-scripts/my2.py`, `original-scripts/my.py` (JSON duplicate), `Oops.ipynb` (Cells 26–28) | `data/sample_notes.txt` | `main.py` (`--demo` / CLI) | `tests/test_file_manager.py` |
| 03 | `projects/03-ride-sharing-oop-system` | A: Standalone App | `original-notebooks/Oops.ipynb` (Cells 13–25) | None | `main.py` (`--demo` / CLI) | `tests/test_ride_sharing.py` |
| 04 | `projects/04-restaurant-billing-and-qr-payment` | A: Standalone App | `original-notebooks/basic.ipynb` (Cells 62–63) | `.env.example` (replaces personal `qr.jpeg`) | `main.py` (`--demo` / CLI) | `tests/test_billing.py` |
| 05 | `projects/05-even-odd-number-betting-game` | A: Standalone App | `original-notebooks/Untitled5.ipynb` (Cells 13–16) | None | `main.py` (`--demo` / CLI / `--gui`) | `tests/test_engine.py` |
| 06 | `projects/06-student-database-manager` | A: Database App | `original-notebooks/sql.ipynb` (Cells 1–16) | `.env.example`, local SQLite | `main.py` (`--demo` / `--backend sqlite\|mysql` / `--gui`) | `tests/test_database.py` |
| 07 | `projects/07-nba-player-data-analysis` | B: Data Analysis | `original-notebooks/Panda.ipynb` (Cells 18–19, 29, 44–70) | `data/nba.csv` | `main.py` | `tests/test_analysis.py` |
| 08 | `projects/08-airline-flight-delay-analysis` | B: Data Analysis | `original-notebooks/Panda.ipynb` (Cells 16–41), `Panda (2).ipynb` (Cells 16–18) | `data/airlines.csv` | `main.py` | `tests/test_analysis.py` |
| 09 | `projects/09-solar-power-generation-prediction` | C: Machine Learning | `original-notebooks/ML.ipynb` (Cells 1–30) | `data/solarpowergeneration.csv` | `main.py` | `tests/test_model.py` |
| 10 | `projects/10-crop-recommendation-system` | C: Machine Learning | `original-notebooks/ML.ipynb` (Cells 38–66) | `data/Crop_recommendation.csv` | `main.py` | `tests/test_model.py` |
| 11 | `projects/11-mall-customer-segmentation` | C: Machine Learning | `original-notebooks/ML.ipynb` (Cells 67–77) | `data/Mall_Customers.csv` | `main.py` | `tests/test_model.py` |

## Archived Learning Material (`learning-archive/`)
- `original-notebooks/`: All 9 original `.ipynb` files preserved byte-for-byte.
- `original-scripts/`: `bank.py`, `my2.py`, and `my.py` (noted as nbformat JSON with `.py` extension).
- `original-exercises/`: `data.txt`, `server.txt`.
- `original-datasets/`: Original copies of the 5 active CSV datasets.
- `original-assets/`: `qr.jpeg` (excluded from Git via `.gitignore` due to embedded personal UPI VPA).
- `cleaned-notebooks/`: `matplotlib_cleaned.ipynb`, `ml_diabetes_experiment_cleaned.ipynb`, `algorithms_and_oop_exercises_cleaned.ipynb`.
- `shared-resources/unassigned-datasets/`: `CarPrice_dataset.csv` and `optimized_waste_management_data.csv` (no corresponding notebooks in archive).
