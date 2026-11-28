# Deployment & Local Hosting Guide

> **Security Warning:** `01-oop-banking-system` and `06-student-database-manager` use local demo API-key authentication intended for **local development and educational demonstration only**. Do **not** deploy them publicly on the internet without implementing production authentication (OAuth2/JWT/sessions), HTTPS/TLS, and managed database access controls.

## 1. Local Execution (Recommended for All 11 Projects)
Install dependencies from the repository root:
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```
SQLite databases (`*.db`) are **not** committed to Git; each stateful app automatically creates and seeds its local database on first startup.

## 2. Optional Public Hosting (Data & ML Dashboards — Projects 07–11)
The read-only Streamlit analytics and ML dashboards (`07` through `11`) do not handle private user accounts and can be hosted on **Streamlit Community Cloud** or **Hugging Face Spaces**:
- Set the app directory to `projects/<project-folder>`.
- Install command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.port ${PORT:-8501} --server.address 0.0.0.0`

## 3. Local-Only Utilities
- `02-cli-file-manager` inspects local filesystem directories and must be run locally (`python main.py --demo`).
