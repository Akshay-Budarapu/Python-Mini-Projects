# GitHub Readiness Report — `Python-Mini-Projects`

## 1. Issues Identified in Previous Audit
1. **Seaborn 0.14+ chart failures (Projects 07 & 08):** 5 `sns.barplot` / `sns.boxplot` calls passed `palette=` without `hue=`, triggering `FutureWarning` in Seaborn 0.13 and hard errors in Seaborn 0.14+.
2. **Sensitive data in `learning-archive/` and docs:** `qr.jpeg` (private UPI QR), personal phone number in `Oops.ipynb` & `PROJECT_AUDIT.md`, hardcoded DB password in `sql.ipynb`, personal UPI string in `basic.ipynb`, and Windows user paths in `Panda.ipynb`, `Panda (2).ipynb`, `ML.ipynb`, and `CHANGELOG.md`.
3. **Committed SQLite `.db` files:** 11 generated `.db` files were bundled in the previous archive (`banking.db`, `rides.db`, `restaurant.db`, `game.db`, `students.db`, plus demo/backup DBs).
4. **Password hashing & unauthenticated APIs:** Project 01 used salted SHA-256 instead of a password KDF, and Projects 01 & 06 exposed account/student REST endpoints without authentication.
5. **Narrow security scanner:** `scripts/security_scan.py` previously skipped root files and `learning-archive/` notebooks.
6. **Documentation & setup ergonomics:** Missing root `requirements.txt`, sequential `cd` commands that failed if run back-to-back, and historical test report not reflecting current verified counts.

## 2. Fixes & Security Improvements Applied
- **Charts repaired:** Fixed all 5 Seaborn `palette=` calls in Projects 07 (`src/analysis.py`, `app.py`) and 08 (`src/analysis.py`) with explicit `hue=` and `legend=False`. Verified **0 `FutureWarning`s** under `python3 -W error::FutureWarning`.
- **Privacy sanitized:** Removed `learning-archive/original-assets/qr.jpeg` from the public package (replaced with `README.md`); sanitized all notebook code cells, outputs, and root docs (`Oops.ipynb`, `basic.ipynb`, `sql.ipynb`, `Panda.ipynb`, `Panda (2).ipynb`, `ML.ipynb`, `PROJECT_AUDIT.md`, `CHANGELOG.md`); added educational header to `learning-archive/original-scripts/bank.py`.
- **Databases removed & ignored:** Removed all 11 generated `.db` files, added `*.db`, `*.sqlite`, `*.sqlite3` to `.gitignore`, made `web_app.py` DB paths env-configurable (`BANK_DB_PATH`, `STUDENT_DB_PATH`) so tests run in-memory, and verified fresh DB auto-initialization on startup.
- **Password KDF & API guards:** Upgraded Project 01 to **PBKDF2-HMAC-SHA256 (260,000 iterations)** with legacy salted-SHA-256 verification & auto-rehash migration; added `X-API-Key` authentication (`401 Unauthorized` on missing/invalid key) to all sensitive endpoints in Projects 01 and 06; added explicit local-only educational disclaimers in `SECURITY.md`, `DEPLOYMENT.md`, and `README.md`.
- **Full-repo security scanner:** Upgraded `scripts/security_scan.py` to scan root files, `projects/`, `scripts/`, `docs/`, `.github/`, and `learning-archive/` (including `.ipynb` cells and outputs) without printing secret values.
- **Docs & dependencies:** Added root `requirements.txt`, fixed subshell launch commands in `README.md`, updated `.github/workflows/ci.yml` to install `-r requirements.txt`, and updated `QUALITY_AND_TESTING_REPORT.md` with exact verified results.

## 3. Remaining Limitations (Disclosed Honestly)
- `pytest`, `ruff`, `streamlit`, `scikit-learn`, `qrcode`, `mysql-connector-python`, and `tkinter` are not pre-installed in this offline sandbox; those paths are configured in `requirements.txt` and `.github/workflows/ci.yml` for local/CI verification.
- Projects 01 and 06 use local demo API keys and are strictly educational demonstrations (not production-hardened for public internet deployment).

## 4. Part 2.1 Final Targeted Corrections
- **Security scanner (`scripts/security_scan.py`):** Removed all hardcoded personal phone numbers and personal UPI identifiers from the scanner itself; replaced with general regex patterns covering phone numbers, non-demo UPI URIs, hardcoded passwords, private keys, API keys, Windows user paths, `.env`/`.db`/`qr.jpeg` artifacts, and expanded formats (`.csv`, `.sql`, `.xml`, `.json`, `.yaml`, `.yml`, `.toml`, `.ini`, `.cfg`, `.py`, `.md`, `.txt`, `.ipynb`). Verified: `SECURITY SCAN PASSED: 0 findings across 146 scanned files (entire repository).`.
- **Remaining notebook & demo phone sanitization:** Replaced realistic-looking phone numbers in `Oops.ipynb`, `sql.ipynb`, and Projects 03 & 06 demo data with unmistakable `000000xxxx` placeholders (source cells and saved outputs).
- **License governance:** Removed unapproved `LICENSE` file and updated root `README.md` to state that no license has been specified yet.
- **Independent test reproduction:** Re-ran all 11 suites with 30s timeouts: **11/11 projects, 35/35 tests passed** (0 failures, 0 hangs).
