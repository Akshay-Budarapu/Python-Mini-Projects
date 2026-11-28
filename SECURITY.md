# Security Policy & Educational Disclaimer

## Important Scope Notice
All 11 projects in `Python-Mini-Projects` are **local educational and portfolio applications**.
- **Do NOT deploy** `01-oop-banking-system` or `06-student-database-manager` to the public internet without full production hardening (HTTPS/TLS, OAuth2 or signed HttpOnly session cookies, RBAC, rate limiting, and audit logging).
- `04-restaurant-billing-and-qr-payment` generates standard UPI URI strings using configurable demo values only and does **not** verify or process live financial payments.

## Implemented Security Controls
1. **Strong Password KDF (Project 01):** Uses `hashlib.pbkdf2_hmac("sha256", ..., 260_000)` with per-account 16-byte random salts (`secrets.token_hex`) and constant-time comparison (`hmac.compare_digest`), plus automatic upgrade migration for any legacy salted SHA-256 records.
2. **API Authentication Guards (Projects 01 & 06):** Account, ledger, statement, student, grade, attendance, and export endpoints enforce an `X-API-Key` header (`BANK_API_TOKEN` / `STUDENT_PORTAL_API_KEY`), returning `401 Unauthorized` to unauthenticated callers.
3. **Parameterized SQL Queries:** All SQLite and MySQL queries use parameterized placeholders (`?` / `%s`) to prevent SQL injection.
4. **No Committed Databases or Secrets:** All `.db`, `.sqlite`, `.sqlite3`, `.env`, and private payment assets (`qr.jpeg`) are excluded from the public repository and blocked by `.gitignore`.
5. **Sanitized Learning Archive:** Personal phone numbers, local paths, hardcoded DB passwords, and personal UPI IDs in historical notebooks under `learning-archive/` have been sanitized with safe placeholders.
6. **Path Traversal Protection (Project 02):** All workspace file paths are resolved and verified against the configured root directory.
7. **Full-Repository Security Scanner:** Run `python scripts/security_scan.py` to scan root files, `projects/`, `scripts/`, `docs/`, `.github/`, and `learning-archive/` (including Jupyter notebook cells and outputs).
