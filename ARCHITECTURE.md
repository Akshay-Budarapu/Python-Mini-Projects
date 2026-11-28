# Repository Architecture — `Python-Mini-Projects`

## 1. Design Philosophy
`Python-Mini-Projects` is organized as a **single monorepo** containing **11 independent, self-contained Python applications** alongside a preserved `learning-archive/`. Each project owns its domain logic (`src/`), persistence/data (`data/`), interface (`web_app.py` / `app.py` / `main.py`), dependency manifest (`requirements.txt`), tests (`tests/`), and documentation (`README.md`). Projects do **not** share a coupled runtime framework so any single project can be studied, installed, or extracted independently.

## 2. Hybrid Interface Architecture
Each project uses the interface best matched to its domain:

| Interface Pattern | Projects | Technology | Rationale |
| :--- | :--- | :--- | :--- |
| **FastAPI Web Dashboard + CLI** | 01, 03, 04, 05, 06 | FastAPI + Uvicorn + Responsive HTML/CSS/JS + `argparse` CLI | Management apps, POS workflows, and browser games benefit from forms, tables, REST APIs, and instant feedback without heavy frontend build toolchains. |
| **CLI-First Utility + Web Explorer** | 02 | `argparse` CLI (`main.py`) + FastAPI Analytics UI (`web_app.py`) | File managers belong in the terminal (with `--dry-run` safety), while storage breakdown and duplicate-hash reports are easier to inspect visually. |
| **Streamlit Analytics/ML Dashboard + CLI** | 07, 08, 09, 10, 11 | Streamlit (`app.py`) + Matplotlib/Seaborn + `argparse` CLI (`main.py`) | Interactive filtering, parameter sliders, model evaluation tabs, and CSV/JSON downloads are natural fits for Streamlit while `main.py` enables headless batch runs and CI testing. |

## 3. Clean Layer Separation (Per Project)
```text
projects/<NN-project-name>/
├── src/               # Pure domain models, validation, DB repositories, analytics/ML pipelines
├── main.py            # CLI entry point (headless & scriptable)
├── web_app.py         # FastAPI web app + REST API (Projects 01–06)
├── app.py             # Streamlit interactive dashboard (Projects 07–11)
├── data/              # Source CSV datasets or sample data
├── outputs/           # Generated reports, charts, receipts, or demo DBs
├── screenshots/       # Verified PNG screenshots referenced in READMEs
├── tests/             # Pytest & unittest compatible automated test suites
├── requirements.txt   # Minimal per-project dependencies
└── README.md          # Complete project documentation
```

## 4. Data & Persistence Standards
- **Monetary calculations (Projects 01, 04):** `decimal.Decimal` with `ROUND_HALF_UP` to prevent binary floating-point rounding drift.
- **Relational persistence (Projects 01, 03, 04, 05, 06):** SQLite via Python's `sqlite3` with parameterized queries (`?`), explicit schema initialization, and context-managed connections. Project 06 also retains environment-configured MySQL compatibility.
- **Machine Learning (Projects 09–11):** `scikit-learn` primary pipelines with leakage-free `StandardScaler` fitting strictly on training folds and deterministic `random_state=42`, plus transparent NumPy/SciPy fallback implementations for offline environments.

## 5. Security & Quality Controls
- Zero hardcoded credentials or personal payment identifiers (`qr.jpeg` quarantined in `.gitignore`).
- Salted SHA-256 password hashing with `hmac.compare_digest` (Project 01).
- Path traversal protection and `--dry-run` safeguards for batch file operations (Project 02).
- Automated CI via GitHub Actions (`.github/workflows/ci.yml`) running syntax checks, Ruff linting, and Pytest across Python 3.11 and 3.12.
