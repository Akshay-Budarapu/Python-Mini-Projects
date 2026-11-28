# File Change Report (Part 2 Repair & Sanitization)

## Files Added
- `requirements.txt` — Consolidated root dependency manifest for one-step installation and CI.
- `learning-archive/original-assets/README.md` — Explains why private `qr.jpeg` was excluded from the public package.
- `docs/GITHUB_READINESS_REPORT.md` — Full audit of issues found, fixes applied, and remaining limitations.
- `docs/FILE_CHANGE_REPORT.md` — This inventory of all added, modified, and removed files.

## Files Removed From Public Package (With Reason)
- `learning-archive/original-assets/qr.jpeg` — Removed because it encoded a personal payment UPI QR code.
- 11 auto-generated SQLite `.db` files (`projects/01-oop-banking-system/data/banking.db`, `outputs/demo_banking.db`, `projects/03-ride-sharing-oop-system/data/rides.db`, `outputs/demo_rides.db`, `projects/04-restaurant-billing-and-qr-payment/data/restaurant.db`, `outputs/demo_restaurant.db`, `projects/05-even-odd-number-betting-game/data/game.db`, `outputs/demo_game.db`, `projects/06-student-database-manager/data/students.db`, `outputs/demo_students.db`, `outputs/students_backup.db`) — Removed so no generated or potentially personal databases are published; all apps auto-create fresh DBs on startup.

## Files Modified
- `projects/07-nba-player-data-analysis/src/analysis.py` & `app.py` — Fixed 4 Seaborn `palette=` without `hue=` calls.
- `projects/08-airline-flight-delay-analysis/src/analysis.py` — Fixed 1 Seaborn `palette=` without `hue=` call.
- `projects/01-oop-banking-system/src/bank.py`, `web_app.py`, `tests/test_bank.py` — Upgraded password hashing to PBKDF2-HMAC-SHA256 (260,000 iterations + legacy migration), added `X-API-Key` auth guard + `BANK_DB_PATH` env var + 2 new security tests.
- `projects/06-student-database-manager/web_app.py`, `tests/test_database.py` — Added `X-API-Key` auth guard + `STUDENT_DB_PATH` env var + 1 new security test.
- `learning-archive/original-notebooks/{Oops,basic,sql,Panda,Panda (2),ML}.ipynb` — Sanitized personal phone number, hardcoded DB password, personal UPI string, and local Windows user paths in code cells and outputs; added educational archive notice.
- `learning-archive/original-scripts/bank.py` — Added historical educational disclaimer header.
- `scripts/security_scan.py` — Upgraded to scan entire repository (root, projects, docs, scripts, learning-archive, `.ipynb` cells & outputs, `.db`/`.env`/`qr.jpeg` checks).
- `.gitignore`, `.github/workflows/ci.yml`, `README.md`, `DEVELOPMENT.md`, `DEPLOYMENT.md`, `SECURITY.md`, `CHANGELOG.md`, `PROJECT_AUDIT.md`, `QUALITY_AND_TESTING_REPORT.md` — Repaired documentation, ignore rules, and CI setup.

## Files Renamed
- None (all 11 project folder names and module paths preserved intact).

## Part 2.1 Final Pass Changes
- **Removed (1):** `LICENSE` — Removed unapproved MIT license until the author confirms their preferred license.
- **Modified:**
  - `scripts/security_scan.py` — Removed hardcoded personal data; implemented general regex patterns and expanded file-type coverage (`.csv`, `.sql`, `.xml`, `.json`, `.yaml`, `.yml`, `.toml`, `.ini`, `.cfg`, `.py`, `.md`, `.txt`, `.ipynb`).
  - `learning-archive/original-notebooks/Oops.ipynb` & `sql.ipynb` — Replaced remaining realistic-looking phone numbers in code cells and saved outputs with `000000xxxx` placeholders.
  - `projects/03-ride-sharing-oop-system/{src/ride_sharing.py, web_app.py, tests/test_ride_sharing.py}` & `projects/06-student-database-manager/{src/database.py, tests/test_database.py}` — Replaced realistic-looking demo phone numbers with unmistakable `000000xxxx` placeholders.
  - `README.md` — Updated License section to state no license is specified yet.
  - `QUALITY_AND_TESTING_REPORT.md`, `docs/GITHUB_READINESS_REPORT.md`, `docs/FILE_CHANGE_REPORT.md` — Recorded Part 2.1 corrections and timed test verification results.
