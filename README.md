# Python-Mini-Projects

A curated, portfolio-ready repository of **11 independent Python applications** covering Object-Oriented Programming, CLI utilities, FastAPI web interfaces, SQLite/MySQL databases, data analysis, visualization, and machine learning—alongside automated tests, genuine screenshots, CI configuration, and a sanitized [`learning-archive/`](learning-archive/).

> **Educational & Security Notice:** All applications in this repository are educational portfolio projects. Banking (`01`) and Student Portal (`06`) web apps are intended for **local demonstration only** (do not deploy publicly without production authentication and TLS). Restaurant UPI QR generation (`04`) uses safe configurable demo values and does not process live payments.

## Project Index

| No. | Project | Category | Interface | Key Tech |
| :---: | :--- | :--- | :--- | :--- |
| 01 | [OOP Banking Management System](projects/01-oop-banking-system/) | Standalone / Web App | FastAPI + CLI | Python, SQLite, `Decimal`, PBKDF2-HMAC-SHA256 |
| 02 | [Workspace CLI File Manager](projects/02-cli-file-manager/) | CLI Utility + Web Explorer | CLI-First + FastAPI | Python, `pathlib`, SHA-256, `zipfile` |
| 03 | [Ride-Sharing Management System](projects/03-ride-sharing-oop-system/) | Standalone / Web App | FastAPI + CLI | Python, OOP, SQLite |
| 04 | [Akshay Restaurant POS & Billing](projects/04-restaurant-billing-and-qr-payment/) | POS Web App + CLI | FastAPI + CLI | Python, SQLite, `Decimal`, UPI URI |
| 05 | [Even-Odd & Number Arcade](projects/05-even-odd-number-betting-game/) | Browser Game + CLI | FastAPI + CLI + Tkinter | Python, SQLite, `random` |
| 06 | [Student Information Portal](projects/06-student-database-manager/) | Database Web App | FastAPI + CLI + Tkinter | Python, SQLite, MySQL, ReportLab PDF |
| 07 | [NBA Player Data Analysis](projects/07-nba-player-data-analysis/) | Data Analysis | Streamlit + CLI | Pandas, Matplotlib, Seaborn, Streamlit |
| 08 | [Airline Flight Delay Analysis](projects/08-airline-flight-delay-analysis/) | Data Analysis | Streamlit + CLI | Pandas, Matplotlib, Seaborn, Streamlit |
| 09 | [Solar Power Generation Prediction](projects/09-solar-power-generation-prediction/) | Machine Learning (Regression) | Streamlit + CLI | scikit-learn, Pandas, NumPy, Streamlit |
| 10 | [Crop Recommendation System](projects/10-crop-recommendation-system/) | Machine Learning (Classification) | Streamlit + CLI | scikit-learn, Pandas, NumPy, Streamlit |
| 11 | [Mall Customer Segmentation](projects/11-mall-customer-segmentation/) | Machine Learning (Clustering) | Streamlit + CLI | scikit-learn, Pandas, NumPy, Streamlit |

## Visual Gallery

| 01 — Banking Management Dashboard | 04 — Restaurant POS & Billing |
| :---: | :---: |
| ![Banking Dashboard](projects/01-oop-banking-system/screenshots/dashboard.png) | ![Restaurant POS](projects/04-restaurant-billing-and-qr-payment/screenshots/dashboard.png) |

| 07 — NBA Payroll Analysis | 09 — Solar Power Residuals |
| :---: | :---: |
| ![NBA Payroll](projects/07-nba-player-data-analysis/screenshots/top10_team_payroll.png) | ![Solar Regression](projects/09-solar-power-generation-prediction/screenshots/actual_vs_predicted_and_residuals.png) |

## Installation & Testing (Run From Repository Root)
Replace `<your-username>` with your GitHub username after publishing:
```bash
git clone https://github.com/<your-username>/Python-Mini-Projects.git
cd Python-Mini-Projects
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Verify compilation, security scan, and all 11 project test suites
python -m compileall -q projects scripts
python scripts/security_scan.py
python scripts/run_all_tests.py
```

## Launching Any Project (Safe Subshell Commands From Root)
Each command runs inside a subshell `( ... )` so your working directory stays at the repository root:
```bash
# FastAPI Web Apps (Projects 01–06; auto-create fresh SQLite DBs on first run)
(cd projects/01-oop-banking-system               && uvicorn web_app:app --reload)
(cd projects/02-cli-file-manager                 && python main.py --demo)
(cd projects/03-ride-sharing-oop-system          && uvicorn web_app:app --reload)
(cd projects/04-restaurant-billing-and-qr-payment && uvicorn web_app:app --reload)
(cd projects/05-even-odd-number-betting-game     && uvicorn web_app:app --reload)
(cd projects/06-student-database-manager         && uvicorn web_app:app --reload)

# Streamlit Dashboards (Projects 07–11) — or run `python main.py` for headless batch outputs
(cd projects/07-nba-player-data-analysis         && streamlit run app.py)
(cd projects/08-airline-flight-delay-analysis    && streamlit run app.py)
(cd projects/09-solar-power-generation-prediction && streamlit run app.py)
(cd projects/10-crop-recommendation-system       && streamlit run app.py)
(cd projects/11-mall-customer-segmentation       && streamlit run app.py)
```

## Repository Structure & Documentation
- [`projects/`](projects/) — 11 self-contained Python mini-projects (each with `src/`, `tests/`, `requirements.txt`, `screenshots/`, and `README.md`)
- [`learning-archive/`](learning-archive/) — Sanitized historical notebooks, scripts, exercises, and datasets preserved for learning traceability
- [`shared-resources/unassigned-datasets/`](shared-resources/unassigned-datasets/) — 2 source datasets without original notebooks
- [`docs/GITHUB_READINESS_REPORT.md`](docs/GITHUB_READINESS_REPORT.md) & [`docs/FILE_CHANGE_REPORT.md`](docs/FILE_CHANGE_REPORT.md) — Repair, sanitization, and GitHub readiness audit
- [`ARCHITECTURE.md`](ARCHITECTURE.md) · [`DEVELOPMENT.md`](DEVELOPMENT.md) · [`DEPLOYMENT.md`](DEPLOYMENT.md) · [`SECURITY.md`](SECURITY.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md)
- [`QUALITY_AND_TESTING_REPORT.md`](QUALITY_AND_TESTING_REPORT.md) · [`PROJECT_AUDIT.md`](PROJECT_AUDIT.md) · [`PROJECT_INDEX.md`](PROJECT_INDEX.md) · [`CHANGELOG.md`](CHANGELOG.md)

## License & Author
No license has been specified yet. All rights are reserved by the author until a license is explicitly chosen.  
**Author:** Akshay Budarapu
