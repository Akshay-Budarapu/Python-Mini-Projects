# Initial Repository Assessment — `Python-Mini-Projects`

**Assessment Date:** November 2026  
**Scope:** Complete inspection of all 11 projects, root documentation, datasets, tests, archived notebooks, and Git status prior to v2 engineering transformation.

## 1. Existing Repository Structure
- **Root documentation:** `README.md`, `CHANGELOG.md`, `PROJECT_AUDIT.md`, `PROJECT_INDEX.md`, `QUALITY_AND_TESTING_REPORT.md`, `LINKEDIN_PROJECT_DESCRIPTIONS.md`, `LICENSE`, `.gitignore`.
- **Projects (`projects/`):** 11 standalone folders (`01-oop-banking-system` through `11-mall-customer-segmentation`), each with `main.py`, `src/`, `tests/`, `README.md`, `requirements.txt`, and `data/` / `outputs/` where applicable.
- **Learning Archive (`learning-archive/`):** All 9 original `.ipynb` notebooks, 3 original `.py` scripts, 2 text files, 5 original CSV datasets, 3 cleaned notebooks, and `original-assets/qr.jpeg` (quarantined in `.gitignore`).
- **Unassigned Datasets (`shared-resources/unassigned-datasets/`):** `CarPrice_dataset.csv` and `optimized_waste_management_data.csv` (no source notebooks).
- **Git Status:** Not yet initialized as a Git repository (`not a git repository`); no remote configured.

## 2. Baseline Functionality & Test Verification
Baseline automated verification executed directly via `python3 -m unittest` across all 11 projects prior to v2 upgrades:
- **32/32 baseline unit tests pass** across the 11 projects.
- **Strengths:** Clean separation from `learning-archive/`, portable relative paths, zero hardcoded credentials in `projects/`, salted SHA-256 hashing in Project 01, parameterized SQL in Project 06, leakage-free scaling in Projects 09–11, and verified CSV schemas (5 active datasets: `nba.csv` 458×9, `airlines.csv` 4,408×24, `solarpowergeneration.csv` 4,213×21, `Crop_recommendation.csv` 2,200×8 with 22 classes, `Mall_Customers.csv` 200×5).

## 3. Identified Gaps & Technical Debt
| Project | Current Limitation / Technical Debt | Planned v2 Upgrade |
| :--- | :--- | :--- |
| 01 Banking | Single-account in-memory only; float money; CLI-only | Multi-account SQLite persistence, customer profiles, account types (Savings/Checking), transfers, interest calculation, `Decimal` money, account statements, FastAPI web dashboard + CLI |
| 02 File Manager | Single-file line editing only; no directory/batch/duplicate/backup features | Full directory explorer, recursive search/filter, batch rename/move with `--dry-run`, SHA-256 duplicate finder, storage analytics, backup/restore, operation logs, CLI + FastAPI web explorer |
| 03 Ride-Sharing | In-memory only; basic dispatch; no ratings or revenue analytics | SQLite persistence, rider/driver registration, vehicle types with tiered fares, ratings, simulated trip status workflow, driver performance & revenue analytics, FastAPI web dashboard + CLI |
| 04 Restaurant Billing | Single-order CLI; float money; no order history or sales analytics | `Decimal` accounting, categorized menu & inventory tracking, coupon codes, persistent SQLite order history, itemized receipts, safe configurable UPI QR URI, sales analytics, FastAPI POS web app + CLI |
| 05 Betting Game | CLI + Tkinter only; no profiles, difficulty levels, leaderboards, or achievements | Player profiles, 3 game modes & difficulty tiers, SQLite leaderboard, achievements, win/loss statistics, FastAPI browser game UI + preserved CLI & Tkinter |
| 06 Student DB | Basic 5-field CRUD only; no courses, attendance, grades, CSV/PDF export, or backup | Courses/classes, attendance tracking, grades & GPA/performance analytics, CSV import/export, ReportLab PDF student reports, DB backup/restore, FastAPI web dashboard + CLI (SQLite + MySQL compatible) |
| 07 NBA Analysis | Static script + 3 PNGs; no interactive player/team comparison | Interactive Streamlit dashboard (`app.py`) with player explorer, head-to-head comparison, team/position/salary analytics, CSV download + enhanced CLI |
| 08 Airline Delays | Static script + 3 PNGs; no interactive airport/seasonal filtering | Interactive Streamlit dashboard (`app.py`) with airport comparison, delay causes, seasonal/monthly trends, downloadable filtered reports + enhanced CLI |
| 09 Solar Prediction | Single Linear Regression model only; no model comparison or residual plot | Multi-model comparison (Linear, Ridge, Decision Tree/Ensemble when sklearn available + NumPy Ridge/OLS), residual analysis, prediction history, Streamlit ML dashboard (`app.py`) + enhanced CLI |
| 10 Crop Recommendation | Single Decision Tree; no model comparison or per-class metrics | Stratified multi-model comparison, per-class precision/recall/F1 table, confidence/probability output, prediction history, Streamlit dashboard (`app.py`) + enhanced CLI |
| 11 Mall Segmentation | Fixed K=5 CLI script; no dynamic K selector or feature subset controls | Interactive Streamlit dashboard (`app.py`) with dynamic K slider (2–10), feature selection, Elbow & Silhouette analysis, cluster comparison & CSV export + enhanced CLI |

## 4. Risks & Preservation Requirements
- **Strict preservation:** All files in `learning-archive/` and `shared-resources/` must remain untouched.
- **Privacy risk:** `learning-archive/original-assets/qr.jpeg` contains a real personal UPI VPA (`<redacted-personal-upi-uri>`) and must remain excluded via `.gitignore` and never appear in commits, screenshots, or docs.
- **Offline sandbox constraints:** `fastapi`, `uvicorn`, `chromium`, `selenium`, `reportlab`, `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, and `sqlite3` are installed; `streamlit`, `scikit-learn`, `pytest`, and `ruff` are not pre-installed in the offline sandbox. All Streamlit dashboards and scikit-learn paths will be carefully authored, syntax-checked, and documented honestly alongside verified sandbox executions.
