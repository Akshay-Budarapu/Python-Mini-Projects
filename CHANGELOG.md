## v2.0.0 — Full Engineering Transformation
- **Hybrid Interface Architecture:** Added 6 FastAPI + responsive HTML/CSS/JS web applications (`web_app.py`) for Projects 01–06 and 5 interactive Streamlit dashboards (`app.py`) for Projects 07–11, while preserving all CLI entry points.
- **Persistent Storage & Domain Upgrades:** Added SQLite persistence to Projects 01, 03, 04, 05, and 06; `Decimal` monetary accounting (Projects 01, 04); account transfers & monthly interest (Project 01); path-sandboxed dry-run batch rename, SHA-256 duplicate finder, backup/restore, and JSONL logs (Project 02); tiered fares, ride state machine, ratings, and revenue analytics (Project 03); inventory stock & coupons (Project 04); 3 arcade modes, leaderboard & achievements (Project 05); courses, attendance, grades, CSV import/export, ReportLab PDF report generation, and DB backup (Project 06).
- **ML & Analytics Upgrades:** Added multi-model regression comparison & residual diagnostics (Project 09), verified 22-class crop classification (Project 10), dynamic K clustering (Project 11), and Streamlit interactive exploration (Projects 07–11).
- **Genuine Screenshots & Repository Governance:** Captured 6 live browser dashboard screenshots (Projects 01–06) and 15 executed pipeline charts (Projects 07–11); added `docs/INITIAL_REPOSITORY_ASSESSMENT.md`, `ARCHITECTURE.md`, `DEVELOPMENT.md`, `DEPLOYMENT.md`, `SECURITY.md`, `CONTRIBUTING.md`, `pyproject.toml`, `.github/workflows/ci.yml`, `scripts/run_all_tests.py`, and `scripts/security_scan.py`.

# Changelog

All notable bug fixes, security improvements, and structural enhancements made while transforming the raw `Python.zip` practice archive into the `Python-Mini-Projects` portfolio repository. Original implementations remain untouched in `learning-archive/`.

## Security & Portability Fixes (Repository-Wide)
- **Removed hardcoded credentials:** Replaced hardcoded MySQL credentials in `sql.ipynb` with environment variables (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) and `.env.example` in Project 06.
- **Protected personal UPI QR asset:** Quarantined `qr.jpeg` (which decoded to a personal UPI VPA) in `learning-archive/original-assets/` and added it to `.gitignore` so it is not pushed to GitHub. Project 04 uses a configurable `UPI_VPA` env var defaulting to `demo-restaurant@upi`.
- **Removed personal phone number:** Replaced the real-looking phone number in `Oops.ipynb` Cells 14–15 with placeholder demo numbers and added `masked_phone` display in Project 03.
- **Eliminated hardcoded Windows paths:** Replaced `<LOCAL_USER_DIR>/Downloads\airlines.csv` with portable relative `pathlib.Path` lookups across all data and ML projects.
- **Added `.gitignore` and `LICENSE`:** Excluded `__pycache__/`, `.venv/`, `.ipynb_checkpoints/`, `.env`, temporary DBs, and `qr.jpeg`.

## Per-Project Enhancements
- **01-oop-banking-system:** Fixed typos (`Loggin`), added salted SHA-256 password hashing (`hmac.compare_digest`), 3-attempt account lockout, amount validation, timestamped `Transaction` history, CLI menu, and 6 unit tests.
- **02-cli-file-manager:** Replaced unclear method names (`ar`, `action`), added `FileNotFoundError` & bounds checks, keyword search, file stats, interactive CLI, and 5 unit tests.
- **03-ride-sharing-oop-system:** Added `Ride` dataclass and `RideManager` dispatcher, ride completion releasing driver availability and updating location, phone masking, CLI, and 3 unit tests.
- **04-restaurant-billing-and-qr-payment:** Modularized `OrderCart` and `BillSummary`, added input validation, receipt file export, environment-configured UPI URI generation, optional `qrcode` PNG support with graceful fallback, and 4 unit tests.
- **05-even-odd-number-betting-game:** Separated `BettingGameEngine` from CLI and Tkinter GUI, removed global mutable state, added negative/over-balance wager checks, deterministic RNG seeding, and 4 unit tests.
- **06-student-database-manager:** Added context manager cleanup, SQLite local backend alongside MySQL, full CRUD (`find_by_city`, `delete_student`), input validation, fixed Tkinter form clearing after save, and 2 unit tests.
- **07-nba-player-data-analysis:** Fixed Pandas chained-assignment `FutureWarning`, dropped trailing blank row cleanly, added JSON summary export, 3 visualizations, and 2 unit tests.
- **08-airline-flight-delay-analysis:** Made paths portable, added delay-cause totals, on-time/delay rates, airport rankings, yearly delay trend chart, JSON summary, and 2 unit tests.
- **09-solar-power-generation-prediction:** Fixed `NameError` in Cell 0 and missing `plt.show()` parens, added test MAE/MSE/RMSE/R², standardized coefficient ranking, `predict()` API, 3 diagnostic charts, exact NumPy OLS fallback, and unit test.
- **10-crop-recommendation-system:** Fixed case-sensitive CSV filename, removed broken raw Cell 62, eliminated `StandardScaler` feature-name warning, switched to stratified split, added Macro Precision/Recall/F1, 22×22 confusion matrix, CLI args, NumPy CART fallback, and 2 unit tests.
- **11-mall-customer-segmentation:** Added `random_state=42` for reproducibility, Silhouette Score across `K=2..11`, structured cluster profile summaries, `segmented_customers.csv` export, 3 cluster charts, NumPy K-Means++ fallback, and unit test.
