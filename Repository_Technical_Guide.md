# Python-Mini-Projects — Complete Repository Technical Guide

## 1. Cover and Document Information

| Document Metadata | Details |
| :--- | :--- |
| **Document Title** | Complete Repository Technical Guide — `Python-Mini-Projects` |
| **Document Path** | `Repository_Technical_Guide.md` |
| **Repository URL** | `https://github.com/Akshay-Budarapu/Python-Mini-Projects` |
| **Repository Owner & Author** | Akshay Budarapu |
| **Repository Version** | `v2.0.0` (Full Engineering Transformation + Part 2.1 Security & Quality Pass) |
| **Target Python Runtime** | Python 3.11+ (Configured `target-version = "py311"` in `pyproject.toml`; CI matrix tests Python `3.11` and `3.12`) |
| **Current Verification Date** | 2026-11-29 (Executed on Python `3.11.2`, Linux x86_64 sandbox) |
| **License Status** | No license specified. All rights are reserved by the author until a license is explicitly chosen (no LICENSE file is present in the repository root). |
| **Primary Scope** | Source-level architectural reference, project-by-project implementation walkthrough (Projects 01–11), historical learning archive traceability, database/API/ML/security audit, testing & CI/CD guide, and technical interview handbook. |

> **Source-of-Truth & Safety Notice:** Every architectural description, class/function signature, SQL schema, REST route, dataset profile, and verification result in this guide is derived directly from the inspected repository source code. Applications in this repository are educational portfolio projects. In accordance with  and , **Project 01 (`01-oop-banking-system`)** and **Project 06 (`06-student-database-manager`)** use local demonstration API-key guards (`X-API-Key`) and must **not** be deployed to the public internet without production authentication (OAuth2/JWT/session cookies), HTTPS/TLS, and managed database access controls. **Project 04 (`04-restaurant-billing-and-qr-payment`)** generates standard UPI payment URI strings using safe configurable demo identifiers (`demo-restaurant@upi`) and does **not** process or verify live financial payments.

## 2. Table of Contents

- [1. Cover and Document Information](#1-cover-and-document-information)
- [2. Table of Contents](#2-table-of-contents)
- [3. Executive Overview](#3-executive-overview)
- [4. Repository Identity and Objectives](#4-repository-identity-and-objectives)
  - [4.1 Repository Purpose and Scope](#41-repository-purpose-and-scope)
  - [4.2 Learning Objectives and Engineering Philosophy](#42-learning-objectives-and-engineering-philosophy)
  - [4.3 Evolution from Raw Archive to Portfolio Monorepo](#43-evolution-from-raw-archive-to-portfolio-monorepo)
  - [4.4 Source-vs-Documentation Discrepancy Audit](#44-source-vs-documentation-discrepancy-audit)
- [5. Complete Repository Architecture](#5-complete-repository-architecture)
  - [5.1 Monorepo Subsystem Relationships](#51-monorepo-subsystem-relationships)
  - [5.2 Application Categories and Interface Patterns](#52-application-categories-and-interface-patterns)
  - [5.3 Standard Per-Project Layering](#53-standard-per-project-layering)
  - [5.4 Project Independence vs. Shared Governance](#54-project-independence-vs-shared-governance)
- [6. Directory and File Structure](#6-directory-and-file-structure)
  - [6.1 Complete Repository Directory Tree](#61-complete-repository-directory-tree)
  - [6.2 Root Governance and Documentation Files](#62-root-governance-and-documentation-files)
  - [6.3 Automation Scripts, Reports, and Shared Resources](#63-automation-scripts-reports-and-shared-resources)
- [7. Technology Stack](#7-technology-stack)
  - [7.1 Core Language and Standard Library Modules](#71-core-language-and-standard-library-modules)
  - [7.2 Third-Party Frameworks and Libraries](#72-third-party-frameworks-and-libraries)
  - [7.3 Optional Dependencies and Fallback Engines](#73-optional-dependencies-and-fallback-engines)
- [8. All 11 Project Documentation Chapters](#8-all-11-project-documentation-chapters)
  - [8.1 Project 01 — OOP Banking Management System](#81-project-01--oop-banking-management-system)
  - [8.2 Project 02 — Workspace CLI File Manager](#82-project-02--workspace-cli-file-manager)
  - [8.3 Project 03 — Ride-Sharing Management System](#83-project-03--ride-sharing-management-system)
  - [8.4 Project 04 — Akshay Restaurant POS & Billing](#84-project-04--akshay-restaurant-pos--billing)
  - [8.5 Project 05 — Even-Odd & Number Arcade](#85-project-05--even-odd--number-arcade)
  - [8.6 Project 06 — Student Information Portal](#86-project-06--student-information-portal)
  - [8.7 Project 07 — NBA Player Data Analysis](#87-project-07--nba-player-data-analysis)
  - [8.8 Project 08 — Airline Flight Delay Analysis](#88-project-08--airline-flight-delay-analysis)
  - [8.9 Project 09 — Solar Power Generation Prediction](#89-project-09--solar-power-generation-prediction)
  - [8.10 Project 10 — Crop Recommendation System](#810-project-10--crop-recommendation-system)
  - [8.11 Project 11 — Mall Customer Segmentation](#811-project-11--mall-customer-segmentation)
- [9. Python Concepts and Learning Archive](#9-python-concepts-and-learning-archive)
  - [9.1 Structure and Purpose of `learning-archive/`](#91-structure-and-purpose-of-learning-archive)
  - [9.2 Original Notebooks, Scripts, and Exercises Inventory](#92-original-notebooks-scripts-and-exercises-inventory)
  - [9.3 Cleaned Reference Notebooks (`cleaned-notebooks/`)](#93-cleaned-reference-notebooks-cleaned-notebooks)
  - [9.4 Traceability Map: Archive to Standalone Projects](#94-traceability-map-archive-to-standalone-projects)
  - [9.5 Repository-Wide Python Concepts Catalog (26 Concepts)](#95-repository-wide-python-concepts-catalog-26-concepts)
- [10. Dataset Documentation](#10-dataset-documentation)
  - [10.1 Active Project Datasets (Projects 07–11)](#101-active-project-datasets-projects-0711)
  - [10.2 Unassigned Datasets (`shared-resources/unassigned-datasets/`)](#102-unassigned-datasets-shared-resourcesunassigned-datasets)
- [11. Data Analysis and Machine-Learning Workflows](#11-data-analysis-and-machine-learning-workflows)
  - [11.1 End-to-End Analytical & ML Pipeline Architecture](#111-end-to-end-analytical--ml-pipeline-architecture)
  - [11.2 Paradigm Comparison: EDA, Visualization, Regression, Classification, and Clustering](#112-paradigm-comparison-eda-visualization-regression-classification-and-clustering)
  - [11.3 Leakage Prevention, Reproducibility, and Dual-Backend Design](#113-leakage-prevention-reproducibility-and-dual-backend-design)
- [12. Database and Backend Engineering](#12-database-and-backend-engineering)
  - [12.1 SQLite Persistence Architecture Across Projects 01, 03, 04, 05, and 06](#121-sqlite-persistence-architecture-across-projects-01-03-04-05-and-06)
  - [12.2 Optional MySQL Integration in Project 06](#122-optional-mysql-integration-in-project-06)
  - [12.3 FastAPI Application Design, Pydantic Models, and REST Patterns](#123-fastapi-application-design-pydantic-models-and-rest-patterns)
- [13. Security Engineering](#13-security-engineering)
  - [13.1 Implemented Security Mechanisms and Code Evidence](#131-implemented-security-mechanisms-and-code-evidence)
  - [13.2 Automated Full-Repository Security & Privacy Scanner (`scripts/security_scan.py`)](#132-automated-full-repository-security--privacy-scanner-scriptssecurity_scanpy)
  - [13.3 Historical Archive Sanitization and Asset Quarantine](#133-historical-archive-sanitization-and-asset-quarantine)
  - [13.4 Security Limitations and Threat Model Disclosure](#134-security-limitations-and-threat-model-disclosure)
- [14. Testing and Code Quality](#14-testing-and-code-quality)
  - [14.1 Testing Infrastructure and Dual-Runner Architecture](#141-testing-infrastructure-and-dual-runner-architecture)
  - [14.2 Historical vs. Current Verification Results](#142-historical-vs-current-verification-results)
  - [14.3 Linting (`ruff`), Compilation (`compileall`), and Dependency Strategy](#143-linting-ruff-compilation-compileall-and-dependency-strategy)
- [15. Development Environment and Setup](#15-development-environment-and-setup)
- [16. Execution Guide for All Projects](#16-execution-guide-for-all-projects)
- [17. Troubleshooting](#17-troubleshooting)
- [18. CI/CD and Deployment](#18-cicd-and-deployment)
- [19. Repository-Wide Technical Reference](#19-repository-wide-technical-reference)
  - [19.1 Technology Usage Matrix](#191-technology-usage-matrix)
  - [19.2 Master Project Comparison Table](#192-master-project-comparison-table)
  - [19.3 File Navigation Reference](#193-file-navigation-reference)
  - [19.4 Consolidated Command Reference](#194-consolidated-command-reference)
  - [19.5 Consolidated Architecture Diagrams](#195-consolidated-architecture-diagrams)
- [20. Technical Portfolio and Learning Outcomes](#20-technical-portfolio-and-learning-outcomes)
- [21. Interview Preparation](#21-interview-preparation)
  - [21.1 Repository-Level Architectural Questions](#211-repository-level-architectural-questions)
  - [21.2 Project-Specific Technical Q&A Summary](#212-project-specific-technical-qa-summary)
- [22. Limitations and Future Improvements](#22-limitations-and-future-improvements)
- [23. Glossary](#23-glossary)
- [24. References and Source-Code Navigation](#24-references-and-source-code-navigation)

## 3. Executive Overview

`Python-Mini-Projects` is a monorepo of **11 self-contained Python applications** and a **sanitized historical learning archive** authored by **Akshay Budarapu**. Originally developed as a collection of 22 practice files (`Python.zip`: 9 Jupyter notebooks, 3 Python scripts, 7 CSV datasets, 2 text files, and 1 QR image), the repository underwent a structured two-stage engineering transformation documented in , , [FILE\_CHANGE\_REPORT.md](docs/FILE_CHANGE_REPORT.md), and [GITHUB\_READINESS\_REPORT.md](docs/GITHUB_READINESS_REPORT.md):

1. **Stage 1 — Modular Extraction and Sanitization:** Multi-topic notebooks (`Oops.ipynb`, `basic.ipynb`, `Untitled5.ipynb`, `sql.ipynb`, `Panda.ipynb`, `ML.ipynb`) and standalone scripts (`bank.py`, `my2.py`) were decomposed into 11 independent project directories under , while preserving the original learning files inside  and isolating two unused CSV datasets inside . All personal identifiers (phone numbers, local Windows user paths, hardcoded MySQL passwords, and a personal UPI QR code `qr.jpeg`) were sanitized or quarantined via .
2. **Stage 2 — v2.0.0 Hybrid Interface & Persistence Upgrade (plus Part 2.1 Security Hardening):**
   - **Projects 01–06 (Application, File Utility & Database Systems)** were upgraded with clean domain/service classes under `src/`, automated `unittest`/`pytest` suites under `tests/`, headless CLI runners (`main.py`), and responsive single-page **FastAPI** web dashboards (`web_app.py`). Stateful domain apps (Projects 01, 03, 04, 05, 06) use zero-configuration **SQLite** persistence (`sqlite3`) with automatic schema creation and demo seeding on startup. Project 01 implements **PBKDF2-HMAC-SHA256** (260,000 iterations) with legacy SHA-256 auto-migration, and Projects 01 and 06 enforce **`X-API-Key`** header authentication on their JSON/export endpoints.
   - **Projects 07–08 (Exploratory Data Analysis & Visualization)** provide reproducible **Pandas**, **Matplotlib**, and **Seaborn** batch pipelines (`src/analysis.py`, `main.py`) generating summary JSON artifacts and 150-DPI PNG charts, paired with interactive **Streamlit** dashboards (`app.py`).
   - **Projects 09–11 (Machine Learning: Regression, Classification & Clustering)** implement leakage-free preprocessing (`StandardScaler` fit strictly on training data), deterministic splitting/initialization (`random_state=42`), diagnostic charts, JSON metric reports, **Streamlit** prediction/clustering UIs (`app.py`), and dual-backend execution that uses **`scikit-learn`** when installed and transparently falls back to verified pure-**NumPy** implementations (`src/fallback_ols.py`, `src/fallback_tree.py`, `src/fallback_kmeans.py`) in offline environments.

Every project is verified by automated tests executed via  (**11/11 projects passing, 35/35 individual unit tests passing**) and guarded by  (**0 findings across 147 scanned files**).

## 4. Repository Identity and Objectives

### 4.1 Repository Purpose and Scope

- **Canonical Repository:** `https://github.com/Akshay-Budarapu/Python-Mini-Projects`
- **Owner:** Akshay Budarapu
- **Repository Purpose:** To document an authentic progression from foundational Python exercises and Jupyter notebook experiments to modular, tested, multi-interface software applications covering Object-Oriented Programming (OOP), filesystem automation, relational database CRUD (SQLite and optional MySQL), financial `Decimal` calculations, REST APIs (FastAPI), desktop GUIs (Tkinter), exploratory data analysis (Pandas/Seaborn), and supervised/unsupervised machine learning (scikit-learn/NumPy + Streamlit).

### 4.2 Learning Objectives and Engineering Philosophy

As defined in  and , the repository is governed by five core engineering rules:

1. **Strict Project Independence:** Every project under `projects/<NN-project-name>/` is self-contained with its own `src/` package, entry points (`main.py`, plus `web_app.py` or `app.py`), `tests/` suite, `requirements.txt`, `screenshots/`, and `README.md`. No shared internal Python package couples the 11 projects together, allowing any individual project to be cloned, studied, or run in isolation.
2. **Separation of Domain Logic from User Interfaces:** Business rules, database repositories, and ML pipelines reside strictly in `src/`. User interfaces—whether `argparse` CLI (`main.py`), FastAPI REST/HTML (`web_app.py`), Streamlit (`app.py`), or Tkinter (`src/gui.py`)—act as thin adapters over `src/`.
3. **Portfolio Authenticity (Zero Fabricated Projects):** Only workflows genuinely authored in the original learning archive were promoted to `projects/`. When two CSV files in the original archive (`CarPrice_dataset.csv` and `optimized_waste_management_data.csv`) were found to have no corresponding notebook or script, they were placed in  rather than used to fabricate synthetic projects.
4. **Non-Destructive Historical Traceability:** Original notebooks and scripts are preserved in  (with only sensitive personal data sanitized) so reviewers can trace how early code evolved into production-structured modules.
5. **Zero-Config Local Reproducibility & Ephemeral Persistence:** SQLite `.db` files are excluded from Git via . Every database-backed project automatically initializes its schema and seeds deterministic demo records on first startup, and all unit tests run against isolated `:memory:` or `tempfile.TemporaryDirectory` instances.

### 4.3 Evolution from Raw Archive to Portfolio Monorepo

The table below summarizes the repository's transformation across its documented milestones ([INITIAL\_REPOSITORY\_ASSESSMENT.md](docs/INITIAL_REPOSITORY_ASSESSMENT.md), , , and [FILE\_CHANGE\_REPORT.md](docs/FILE_CHANGE_REPORT.md)):

| Phase | State / Milestone | Key Characteristics & Engineering Changes |
| :--- | :--- | :--- |
| **Phase 0** | Raw Practice Archive (`Python.zip`) | 22 loose files (9 `.ipynb` notebooks, 3 `.py` scripts, 7 `.csv` files, 2 `.txt` files, `qr.jpeg`). Contained hardcoded local paths (`<LOCAL_USER_DIR>/Downloads\airlines.csv`), hardcoded MySQL root credentials, realistic phone numbers, a personal UPI QR code, syntax/runtime errors in several notebook cells, and mixed topics inside single notebooks. |
| **Phase 1** | v1 Modular Extraction & Baseline Tests | Decomposed multi-topic notebooks into 11 standalone CLI projects (`projects/01-*` to `11-*`), archived original files in `learning-archive/`, created 3 cleaned reference notebooks in `learning-archive/cleaned-notebooks/`, isolated 2 unassigned datasets in `shared-resources/unassigned-datasets/`, and established 32 baseline unit tests. |
| **Phase 2** | v2.0.0 Full Engineering Transformation | Upgraded Projects 01, 03, 04, 05, 06 to persistent SQLite backends; added FastAPI web apps (`web_app.py`) to Projects 01–06 and Streamlit dashboards (`app.py`) to Projects 07–11; expanded domain features (transfers, interest, SHA-256 duplicates, dry-run batch rename, ZIP backup, tiered ride fares, state machine, ratings, inventory stock, coupons, 3 arcade modes, achievements, courses/grades/attendance, ReportLab PDF export, multi-model regression, stratified classification, dynamic K clustering); captured 21 genuine PNG screenshots/charts. |
| **Phase 3** | Part 2 & Part 2.1 Security, Privacy & QA Pass | Upgraded Project 01 password hashing to PBKDF2-HMAC-SHA256 (260,000 iterations) with legacy SHA-256 migration; added `X-API-Key` authentication guards to Projects 01 and 06; fixed 5 Seaborn `palette=` without `hue=` deprecations in Projects 07 and 08; removed 11 generated `.db` files and unapproved `LICENSE`; sanitized remaining phone numbers to `000000xxxx`; upgraded `scripts/security_scan.py` to scan 146 files with general regex patterns; verified 35/35 passing unit tests. |

### 4.4 Source-vs-Documentation Discrepancy Audit

During Phase 1 discovery for this guide, every existing Markdown file, configuration file, and source file was cross-checked. In accordance with Section 2.4 of the documentation requirements, the following **11 verified discrepancies** between existing documentation/UI wrappers and the actual source code were identified and are documented below so developers are never misled:

| # | Location | Existing Claim or Code State | Actual Verified Source Reality | Impact & Resolution in This Guide |
| :---: | :--- | :--- | :--- | :--- |
| **D-01** |  &  | `projects/01/README.md` states `"7/7 unit tests pass"` and `"salted SHA-256 authentication"` (also in `web_app.py` subtitle). |  contains **9 unit tests** (all 9 pass).  uses **PBKDF2-HMAC-SHA256 (260,000 iterations)** with legacy salted-SHA-256 auto-migration. | Documented exact 9 test cases and PBKDF2-HMAC-SHA256 KDF in Section 8.1. |
| **D-02** |  | States `"2/2 unit tests pass on SQLite"`. |  contains **3 unit tests** (including `test_api_auth_guard_rejects_unauthenticated`), and all 3 pass. | Documented all 3 unit tests in Section 8.6. |
| **D-03** |  | Line 9 executes `from src.engine import BettingGameEngine` and calls `engine.play_even_odd(choice, bet)`. | In v2.0.0,  replaced `BettingGameEngine` with `GameService` (`play_round(username, mode, choice, bet)`). Running `python main.py --gui` raises `ImportError: cannot import name 'BettingGameEngine' from 'src.engine'`. | Disclosed in Section 8.5 and Section 17 (Troubleshooting) with exact explanation and fix pattern. |
| **D-04** |  | Header HTML includes `<a href="/api/export/csv" target="_blank">` and `<a href="/api/export/pdf" target="_blank">`. | Both `/api/export/csv` and `/api/export/pdf` require `Depends(require_api_key)` (`X-API-Key` HTTP header). Standard browser `<a href>` clicks do not attach custom headers, returning `401 Unauthorized` unless fetched via `curl -H "X-API-Key: ..."` or JS `fetch()`. Note: Project 01's `/api/statement/{account_number}` `<a href>` link has the same behavior. | Documented in Sections 8.1, 8.6, 12.3, and 17 with exact `curl` commands for authenticated downloads. |
| **D-05** |  &  | `requirements.txt` comment and `PROJECT_INDEX.md` mention running with `--backend sqlite|mysql`. |  defines only `--demo` and `--gui` CLI flags (not `--backend`). MySQL mode is invoked programmatically via `StudentDatabase(backend="mysql")` in Python code. | Clarified exact CLI flags vs. programmatic `StudentDatabase(backend="mysql")` instantiation in Section 8.6. |
| **D-06** |  | Module docstring states `"Preserves OOP inheritance (User -> Rider, Driver)"` and `VALID_TRANSITIONS` includes `"REQUESTED": {"IN_PROGRESS", "CANCELLED"}`. | In v2.0.0, `src/ride_sharing.py` was refactored to a relational service (`RidePlatform` + `RideRecord` dataclass) where `request_ride()` inserts new rides directly in `'IN_PROGRESS'` status. The `User`/`Rider`/`Driver` class hierarchy lives in `learning-archive/original-notebooks/Oops.ipynb` (Cells 14–26). | Clarified the exact relationship between the archive's `User`/`Rider`/`Driver` classes and `src/ride_sharing.py`'s `RidePlatform` in Section 8.3. |
| **D-07** |  & `requirements.txt` | Mentions optional `qrcode>=7.4` and `Pillow>=10.0` for PNG QR image rendering. | In v2.0.0,  generates the RFC-compliant `upi://pay?...` URI string via `build_upi_uri()` and embeds it in SQLite and receipts, while `qrcode.make()` / `PIL.Image.open()` remain in `learning-archive/original-notebooks/basic.ipynb` (Cells 63–64). | Documented accurately in Section 8.4 and Section 11. |
| **D-08** |  &  | Describe v1 class names (`Bank`, `FileManager`, `RideManager`, `OrderCart`, `BillSummary`, `BettingGameEngine`) and v1 test counts (32 tests). | Those descriptions reflect the Phase 1 (v1) CLI extraction before the v2.0.0 FastAPI/Streamlit/SQLite transformation and Part 2.1 security upgrades (35 tests). | Explained in Section 6.2 so readers understand why v1 names appear in `LINKEDIN_PROJECT_DESCRIPTIONS.md`. |
| **D-09** |  | Line 25 (historical v1 section) mentions `"Added .gitignore and LICENSE"`. | As documented in [FILE\_CHANGE\_REPORT.md](docs/FILE_CHANGE_REPORT.md) (Part 2.1) and , `LICENSE` was intentionally removed so no unapproved license is claimed. | Clarified in Section 1 and Section 6.2. |
| **D-10** |  | Directory contains 4 PNG files (`actual_vs_predicted.png`, `actual_vs_predicted_and_residuals.png`, `target_distribution.png`, `top_feature_coefficients.png`). | `SolarPowerPredictor._generate_charts()` in `src/model.py` generates 3 charts (`target_distribution.png`, `actual_vs_predicted_and_residuals.png`, `top_feature_coefficients.png`); `actual_vs_predicted.png` is a retained v1 chart artifact. | Documented in Section 8.9 directory structure. |
| **D-11** |  | Line 1 begins with `git config --global user.name "Akshay Budarapu"class FileManager:`. | Preserved byte-for-byte from the original practice archive (where a terminal command was accidentally pasted before `class FileManager:`), causing a `SyntaxError` if imported directly;  and `compileall` exclude `learning-archive/`. | Documented in Section 9.2. |

## 5. Complete Repository Architecture

### 5.1 Monorepo Subsystem Relationships

The repository is structured into six distinct top-level subsystems that separate active application code from historical learning artifacts, unassigned data, quality automation, and governance documentation:

```mermaid
graph TB
    subgraph Root["Repository Root (Governance & Config)"]
        README["README.md / ARCHITECTURE.md"]
        SEC["SECURITY.md / DEPLOYMENT.md / DEVELOPMENT.md"]
        CFG["pyproject.toml / requirements.txt / .gitignore"]
    end

    subgraph CI_Scripts["CI/CD & Quality Automation"]
        GHA[".github/workflows/ci.yml<br/>(Ubuntu · Python 3.11 & 3.12)"]
        SCAN["scripts/security_scan.py<br/>(8 Regex Rules · 146 Files)"]
        RUNNER["scripts/run_all_tests.py<br/>(pytest / unittest Runner)"]
    end

    subgraph Archive["learning-archive/ (Historical Source of Truth)"]
        ORIG_NB["original-notebooks/<br/>(9 .ipynb files)"]
        ORIG_SC["original-scripts/<br/>(bank.py, my2.py, my.py)"]
        ORIG_EX["original-exercises/<br/>(data.txt, server.txt)"]
        ORIG_DS["original-datasets/<br/>(5 active .csv files)"]
        ORIG_AS["original-assets/<br/>(README.md; qr.jpeg quarantined)"]
        CLEAN_NB["cleaned-notebooks/<br/>(3 reference .ipynb files)"]
    end

    subgraph Projects["projects/ (11 Independent Applications)"]
        subgraph CatA["Category A: Standalone, CLI & Database Web Apps (01–06)"]
            P01["01-oop-banking-system<br/>(FastAPI + CLI + SQLite + PBKDF2)"]
            P02["02-cli-file-manager<br/>(CLI-First + FastAPI + pathlib/SHA-256/ZIP)"]
            P03["03-ride-sharing-oop-system<br/>(FastAPI + CLI + SQLite)"]
            P04["04-restaurant-billing-and-qr-payment<br/>(FastAPI POS + CLI + SQLite + Decimal)"]
            P05["05-even-odd-number-betting-game<br/>(FastAPI + CLI + Tkinter + SQLite)"]
            P06["06-student-database-manager<br/>(FastAPI + CLI + Tkinter + SQLite/MySQL + PDF)"]
        end
        subgraph CatB["Category B: Data Analysis & Visualization (07–08)"]
            P07["07-nba-player-data-analysis<br/>(Streamlit + CLI + Pandas/Seaborn)"]
            P08["08-airline-flight-delay-analysis<br/>(Streamlit + CLI + Pandas/Seaborn)"]
        end
        subgraph CatC["Category C: Machine Learning Pipelines (09–11)"]
            P09["09-solar-power-generation-prediction<br/>(Streamlit + CLI + Linear/Ridge/RF + OLS Fallback)"]
            P10["10-crop-recommendation-system<br/>(Streamlit + CLI + DecisionTree + CART Fallback)"]
            P11["11-mall-customer-segmentation<br/>(Streamlit + CLI + KMeans + KMeans++ Fallback)"]
        end
    end

    subgraph Shared["shared-resources/"]
        UNASSIGNED["unassigned-datasets/<br/>(CarPrice_dataset.csv,<br/>optimized_waste_management_data.csv)"]
    end

    subgraph Docs["docs/ (Historical Engineering Reports)"]
        REPORTS["INITIAL_REPOSITORY_ASSESSMENT.md<br/>GITHUB_READINESS_REPORT.md<br/>FILE_CHANGE_REPORT.md"]
        GUIDE["Repository_Technical_Guide.md (root)"]
    end

    Archive -->|"Extracted & Engineered into"| Projects
    ORIG_DS -->|"Copied to projects/07..11/data/"| CatB
    ORIG_DS -->|"Copied to projects/07..11/data/"| CatC
    CFG --> CI_Scripts
    GHA --> SCAN
    GHA --> RUNNER
    RUNNER -->|"Executes 11 isolated test suites"| Projects
    SCAN -->|"Audits all 146 files"| Root
    SCAN -->|"Audits"| Projects
    SCAN -->|"Audits"| Archive
    SCAN -->|"Audits"| Shared
    SCAN -->|"Audits"| Docs
```

How the six directories relate to one another:
- **learning-archive/ vs. projects/:** `learning-archive/` holds the raw notebooks and scripts from the author's initial Python coursework (`bank.py`, `my2.py`, `Oops.ipynb`, `basic.ipynb`, `Untitled5.ipynb`, `sql.ipynb`, `Panda.ipynb`, `ML.ipynb`, `basics_python lab 1.ipynb`, `matplotlib.ipynb`). `projects/` holds the 11 modularized, tested applications extracted from those raw files. No runtime import exists between `projects/` and `learning-archive/`.
- **learning-archive/original-datasets/ vs. projects/*/data/:** The 5 CSV datasets actively analyzed in `Panda.ipynb` and `ML.ipynb` (`nba.csv`, `airlines.csv`, `solarpowergeneration.csv`, `Crop_recommendation.csv`, `Mall_Customers.csv`) are preserved in `learning-archive/original-datasets/` and copied into `projects/07-*/data/` through `projects/11-*/data/`. The 2 remaining CSV files from the original archive (`CarPrice_dataset.csv` and `optimized_waste_management_data.csv`) had no corresponding notebook implementation and are stored in `shared-resources/unassigned-datasets/` without being falsely linked to any of the 11 projects.
- **scripts/ and .github/workflows/ci.yml:** Provide repository-wide quality orchestration. `scripts/run_all_tests.py` iterates over every subdirectory in `projects/` and runs its test suite in an isolated subprocess, while `scripts/security_scan.py` scans the repository. `.github/workflows/ci.yml` automates compilation, Ruff linting, security scanning, and test execution on every push or pull request to `main`.
- **docs/:** Houses the three historical engineering audit reports: `INITIAL_REPOSITORY_ASSESSMENT.md`, `GITHUB_READINESS_REPORT.md`, and `FILE_CHANGE_REPORT.md`. The master technical guide is maintained separately in the repository root as `Repository_Technical_Guide.md`.

### 5.2 Application Categories and Interface Patterns

Rather than forcing all 11 projects into a single framework, the repository matches the application architecture to the problem domain:

| Application Type | Projects | Entry Points | Primary State & Storage | Execution Characteristics |
| :--- | :--- | :--- | :--- | :--- |
| **Standalone & Transactional Web Apps** | **01** (Banking), **03** (Ride-Sharing), **04** (Restaurant POS), **05** (Arcade Game) | `web_app.py` (FastAPI + HTML/CSS/JS), `main.py` (`--demo` CLI), plus `src/gui.py` (Tkinter in Project 05) | Local SQLite (`.db` auto-created at runtime; `:memory:` in tests) | Interactive browser UI served by Uvicorn with REST JSON endpoints; headless CLI executes deterministic demo transactions and prints formatted summaries/statements/receipts. |
| **CLI-First Filesystem Utility + Web Explorer** | **02** (Workspace File Manager) | `main.py` (`--root`, `--demo`, `--analytics`, `--duplicates`, `--search`), `web_app.py` (FastAPI read-only explorer) | Sandboxed local filesystem directory (`data/` or `outputs/demo_workspace/`) + append-only `outputs/operations.jsonl` audit log + `.zip` archives | Terminal-first utility for file creation, move/rename, deletion, dry-run batch prefixing, SHA-256 duplicate finding, and ZIP backup/restore; FastAPI dashboard provides visual inspection and UTF-8 file preview. |
| **Multi-Backend Database & Reporting Portal** | **06** (Student Information Portal) | `web_app.py` (FastAPI + `X-API-Key`), `main.py` (`--demo`, `--gui`), `src/gui.py` (Tkinter) | SQLite default (`data/students.db` or `outputs/demo_students.db`) + optional MySQL (`mysql.connector` via env vars) + ReportLab `.pdf` & `.csv` exports | Abstracts SQL placeholder syntax (`?` for SQLite vs. `%s` for MySQL) and DDL auto-increment differences behind `StudentDatabase`; generates downloadable PDF report cards (`outputs/student_report.pdf`). |
| **Exploratory Data Analysis (EDA) Apps** | **07** (NBA Analysis), **08** (Airline Delays) | `main.py` (batch pipeline), `app.py` (Streamlit interactive dashboard) | Static CSV input (`data/*.csv`) -> JSON summary (`outputs/*_summary.json`) + 3 PNG charts (`outputs/*.png`) | `main.py` runs headless with `matplotlib.use("Agg")` to clean data, compute aggregations, and save charts/JSON. `app.py` uses `@st.cache_data` for interactive multi-select filtering, head-to-head tables, and filtered CSV downloads. |
| **Machine Learning Regression, Classification & Clustering Apps** | **09** (Solar Regression), **10** (Crop Classification), **11** (Mall Clustering) | `main.py` (batch train/evaluate/predict CLI), `app.py` (Streamlit ML dashboard) | Static CSV input (`data/*.csv`) -> trained in-memory model + JSON metrics (`outputs/*.json`) + 3 diagnostic PNG charts (`outputs/*.png`) + segmented CSV (Project 11) | `src/model.py` trains models using `scikit-learn` when available or pure-NumPy fallbacks (`src/fallback_*.py`) when offline. `app.py` uses `@st.cache_resource` / interactive sliders to run real-time inference or dynamic-$K$ clustering. |

### 5.3 Standard Per-Project Layering

Every project in `projects/` adheres to a strict three-tier internal layout:

1. **Domain & Persistence / Pipeline Tier (`src/`):** Contains zero UI framework dependencies (no `fastapi` or `streamlit` imports inside `src/`). All data structures (`@dataclass(frozen=True)`), input validation functions, SQLite/MySQL connection managers, Pandas transformations, and ML estimators live here.
2. **Interface Tier (`main.py`, `web_app.py`, `app.py`, `src/gui.py`):**
   - `main.py` provides a headless command-line entry point using `argparse` that runs without a browser or display server.
   - `web_app.py` (Projects 01–06) defines FastAPI routes, Pydantic request models, `X-API-Key` dependencies (Projects 01 & 06), and an embedded responsive HTML5/CSS3/Fetch-JS single-page dashboard (`GET /`).
   - `app.py` (Projects 07–11) defines a multi-tab Streamlit dashboard with sidebar filters, KPI `st.metric` cards, interactive plots/tables, and `st.download_button` exports.
3. **Verification Tier (`tests/test_*.py`):** Standard `unittest.TestCase` suites (compatible with both `pytest` and `python -m unittest`) that instantiate domain services against `:memory:` databases or `tempfile.TemporaryDirectory()` sandboxes so tests never mutate user files or require network access.

### 5.4 Project Independence vs. Shared Governance

While the 11 projects share **zero runtime code imports**, they share a unified repository governance layer at the root:
- **Dependency Consolidation:** Each project has a minimal `projects/<project>/requirements.txt` listing only what that project needs, while root  consolidates all runtime and testing packages (`fastapi`, `uvicorn`, `reportlab`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `streamlit`, `pytest`, `ruff`) for single-command workspace setup.
- **Unified Quality Gate:** Root  centralizes `ruff` linting rules (`line-length = 100`, `target-version = "py311"`, rules `E`, `F`, `W`, `I`, `B`) and `pytest` discovery (`testpaths = ["projects"]`, `python_files = ["test_*.py"]`).

## 6. Directory and File Structure

### 6.1 Complete Repository Directory Tree

The following directory tree reflects the exact verified contents of the repository workspace (187 non-git files total, of which 146 are text/notebook files audited by `scripts/security_scan.py`, plus 21 PNG screenshots, 15 generated output PNG charts, 1 generated PDF report, 1 generated ZIP archive, and 3 `.git`/other metadata files):

```text
Python-Mini-Projects/
├── .github/
│   └── workflows/
│       └── ci.yml                                       # GitHub Actions CI matrix (Python 3.11 & 3.12)
├── .gitignore                                           # Excludes __pycache__, .venv, .env, *.db, qr.jpeg
├── ARCHITECTURE.md                                      # High-level monorepo & hybrid interface design
├── CHANGELOG.md                                         # v1 extraction & v2.0.0 engineering changelog
├── CONTRIBUTING.md                                      # Contributor workflow & archive preservation rules
├── DEPLOYMENT.md                                        # Local execution vs. Streamlit Cloud hosting guide
├── DEVELOPMENT.md                                       # Developer setup, compile, lint, scan & test commands
├── LINKEDIN_PROJECT_DESCRIPTIONS.md                     # Portfolio showcase summaries (written at v1 milestone)
├── PROJECT_AUDIT.md                                     # Cell-by-cell audit of original 22-file Python.zip archive
├── PROJECT_INDEX.md                                     # Traceability map from learning-archive/ to projects/
├── QUALITY_AND_TESTING_REPORT.md                        # Part 2.1 test (35/35) & security scan (0/146) report
├── README.md                                            # Root repository overview, project table & quickstart
├── Repository_Technical_Guide.md                        # Definitive technical documentation
├── SECURITY.md                                          # Security controls, API guards & local-only disclaimers
├── pyproject.toml                                       # Ruff linter & Pytest configuration (Python 3.11+)
├── requirements.txt                                     # Consolidated root dependencies for all 11 projects
├── docs/
│   ├── FILE_CHANGE_REPORT.md                            # Inventory of files added, modified & removed in Part 2/2.1
│   ├── GITHUB_READINESS_REPORT.md                       # Audit of chart fixes, privacy sanitization & KDF/API guards
│   ├── INITIAL_REPOSITORY_ASSESSMENT.md                 # Pre-v2 baseline assessment (32 tests) & upgrade plan
├── learning-archive/
│   ├── cleaned-notebooks/
│   │   ├── algorithms_and_oop_exercises_cleaned.ipynb   # Cleaned Base-13 converter & Linear vs. Binary Search
│   │   ├── matplotlib_cleaned.ipynb                     # Cleaned line/sine, stacked bar & pie chart gallery
│   │   └── ml_diabetes_experiment_cleaned.ipynb         # Cleaned scikit-learn diabetes LogisticRegression experiment
│   ├── original-assets/
│   │   └── README.md                                    # Notice explaining quarantine/removal of personal qr.jpeg
│   ├── original-datasets/
│   │   ├── Crop_recommendation.csv                      # Original copy (2,200 rows × 8 cols)
│   │   ├── Mall_Customers.csv                           # Original copy (200 rows × 5 cols)
│   │   ├── airlines.csv                                 # Original copy (4,408 rows × 24 cols)
│   │   ├── nba.csv                                      # Original copy (458 rows × 9 cols)
│   │   └── solarpowergeneration.csv                     # Original copy (4,213 rows × 21 cols)
│   ├── original-exercises/
│   │   ├── data.txt                                     # Sample 4-line text file used by my2.py
│   │   └── server.txt                                   # Sample 8-line text file used by Oops.ipynb & basic.ipynb
│   ├── original-notebooks/
│   │   ├── ML.ipynb                                     # Original 80-cell ML notebook (Solar, Diabetes, Crop, Mall)
│   │   ├── Oops.ipynb                                   # Original 35-cell OOP notebook (Car, bank, Ride, File, Base13)
│   │   ├── Panda (2).ipynb                              # Original 21-cell early Pandas draft
│   │   ├── Panda.ipynb                                  # Original 74-cell Pandas notebook (Series, Airlines, NBA, Search)
│   │   ├── Untitled5.ipynb                              # Original 23-cell notebook (Decorators, Betting Game, OOP)
│   │   ├── basic.ipynb                                  # Original 104-cell fundamentals & Restaurant POS notebook
│   │   ├── basics_python lab 1.ipynb                    # Original 171-cell Python basics & NumPy 1D–4D array lab
│   │   ├── matplotlib.ipynb                             # Original 18-cell Matplotlib plotting notebook
│   │   └── sql.ipynb                                    # Original 18-cell MySQL & Tkinter student entry notebook
│   └── original-scripts/
│       ├── bank.py                                      # Original Bank class with single-action login state
│       ├── my.py                                        # Duplicate of FileManager saved as raw .ipynb JSON
│       └── my2.py                                       # Original FileManager class for text file line manipulation
├── projects/
│   ├── 01-oop-banking-system/
│   │   ├── README.md
│   │   ├── main.py                                      # CLI entry point (--demo, --statement)
│   │   ├── requirements.txt
│   │   ├── screenshots/dashboard.png
│   │   ├── src/{__init__.py, bank.py}                   # BankingService, AccountRecord, TransactionRecord, PBKDF2
│   │   ├── tests/test_bank.py                           # 9 unit tests
│   │   └── web_app.py                                   # FastAPI web app + X-API-Key guard
│   ├── 02-cli-file-manager/
│   │   ├── README.md
│   │   ├── data/sample_notes.txt
│   │   ├── main.py                                      # CLI entry point (--root, --demo, --analytics, --duplicates, --search)
│   │   ├── outputs/
│   │   │   ├── demo_notes.txt
│   │   │   ├── demo_workspace/{notes/*, reports/*, scripts/*}
│   │   │   ├── operations.jsonl
│   │   │   └── workspace_backup.zip
│   │   ├── requirements.txt
│   │   ├── screenshots/dashboard.png
│   │   ├── src/{__init__.py, file_manager.py}           # WorkspaceFileManager, FileInfo, categorize_extension
│   │   ├── tests/test_file_manager.py                   # 5 unit tests
│   │   └── web_app.py                                   # FastAPI storage analytics & text preview explorer
│   ├── 03-ride-sharing-oop-system/
│   │   ├── README.md
│   │   ├── main.py                                      # CLI entry point (--demo)
│   │   ├── requirements.txt
│   │   ├── screenshots/dashboard.png
│   │   ├── src/{__init__.py, ride_sharing.py}           # RidePlatform, RideRecord, mask_phone, estimate_fare
│   │   ├── tests/test_ride_sharing.py                   # 3 unit tests
│   │   └── web_app.py                                   # FastAPI dispatch & fleet analytics console
│   ├── 04-restaurant-billing-and-qr-payment/
│   │   ├── .env.example                                 # UPI_VPA=demo-restaurant@upi, MERCHANT_NAME=AkshayRestaurant
│   │   ├── README.md
│   │   ├── main.py                                      # CLI entry point (--demo)
│   │   ├── outputs/demo_receipt.txt
│   │   ├── requirements.txt
│   │   ├── screenshots/dashboard.png
│   │   ├── src/{__init__.py, billing.py}                # RestaurantPOS, BillBreakdown, build_upi_uri, mask_card_number
│   │   ├── tests/test_billing.py                        # 4 unit tests
│   │   └── web_app.py                                   # FastAPI POS & checkout web dashboard
│   ├── 05-even-odd-number-betting-game/
│   │   ├── README.md
│   │   ├── main.py                                      # CLI entry point (--demo, --gui)
│   │   ├── requirements.txt
│   │   ├── screenshots/dashboard.png
│   │   ├── src/{__init__.py, engine.py, gui.py}         # GameService, RoundResult, legacy Tkinter gui.py
│   │   ├── tests/test_engine.py                         # 3 unit tests
│   │   └── web_app.py                                   # FastAPI browser arcade UI
│   ├── 06-student-database-manager/
│   │   ├── .env.example                                 # MySQL connection template (DB_HOST, DB_PORT, DB_USER, etc.)
│   │   ├── README.md
│   │   ├── main.py                                      # CLI entry point (--demo, --gui)
│   │   ├── outputs/student_report.pdf
│   │   ├── requirements.txt
│   │   ├── screenshots/dashboard.png
│   │   ├── src/{__init__.py, database.py, gui.py}       # StudentDatabase, Student, validate_student, Tkinter gui.py
│   │   ├── tests/test_database.py                       # 3 unit tests
│   │   └── web_app.py                                   # FastAPI academic portal + X-API-Key guard
│   ├── 07-nba-player-data-analysis/
│   │   ├── README.md
│   │   ├── app.py                                       # Streamlit interactive roster & salary dashboard
│   │   ├── data/nba.csv                                 # 458 raw rows × 9 columns
│   │   ├── main.py                                      # Headless batch pipeline
│   │   ├── outputs/{nba_summary.json, *.png}            # JSON summary + 3 charts
│   │   ├── requirements.txt
│   │   ├── screenshots/*.png                            # 3 verified chart screenshots
│   │   ├── src/{__init__.py, analysis.py}               # load_nba_data, clean_nba_data, generate_visualizations, run_pipeline
│   │   └── tests/test_analysis.py                       # 2 unit tests
│   ├── 08-airline-flight-delay-analysis/
│   │   ├── README.md
│   │   ├── app.py                                       # Streamlit interactive flight delay dashboard
│   │   ├── data/airlines.csv                            # 4,408 rows × 24 columns
│   │   ├── main.py                                      # Headless batch pipeline
│   │   ├── outputs/{airlines_summary.json, *.png}       # JSON summary + 3 charts
│   │   ├── requirements.txt
│   │   ├── screenshots/*.png                            # 3 verified chart screenshots
│   │   ├── src/{__init__.py, analysis.py}               # load_airlines_data, compute_summary, generate_visualizations, run_pipeline
│   │   └── tests/test_analysis.py                       # 2 unit tests
│   ├── 09-solar-power-generation-prediction/
│   │   ├── README.md
│   │   ├── app.py                                       # Streamlit solar output regression dashboard
│   │   ├── data/solarpowergeneration.csv                # 4,213 rows × 21 columns
│   │   ├── main.py                                      # Headless training, evaluation & sample prediction CLI
│   │   ├── outputs/{solar_metrics.json, *.png}          # JSON metrics + diagnostic charts
│   │   ├── requirements.txt
│   │   ├── screenshots/*.png                            # Verified regression diagnostic screenshots
│   │   ├── src/{__init__.py, model.py, fallback_ols.py} # SolarPowerPredictor + NumPy OLS/Ridge fallback
│   │   └── tests/test_model.py                          # 1 unit test
│   ├── 10-crop-recommendation-system/
│   │   ├── README.md
│   │   ├── app.py                                       # Streamlit 22-crop classifier dashboard
│   │   ├── data/Crop_recommendation.csv                 # 2,200 rows × 8 columns (22 balanced crops)
│   │   ├── main.py                                      # CLI with --N, --P, --K, --temperature, --humidity, --ph, --rainfall
│   │   ├── outputs/{crop_metrics.json, *.png}           # JSON metrics + 3 charts (including 22×22 confusion matrix)
│   │   ├── requirements.txt
│   │   ├── screenshots/*.png                            # 3 verified chart screenshots
│   │   ├── src/{__init__.py, model.py, fallback_tree.py}# CropRecommender + NumPy CART Gini Decision Tree fallback
│   │   └── tests/test_model.py                          # 2 unit tests
│   └── 11-mall-customer-segmentation/
│       ├── README.md
│       ├── app.py                                       # Streamlit dynamic-K (2..10) clustering dashboard
│       ├── data/Mall_Customers.csv                      # 200 rows × 5 columns
│       ├── main.py                                      # Headless K=5 segmentation pipeline
│       ├── outputs/{segmentation_report.json, segmented_customers.csv, *.png}
│       ├── requirements.txt
│       ├── screenshots/*.png                            # 3 verified clustering screenshots
│       ├── src/{__init__.py, model.py, fallback_kmeans.py} # run_segmentation + NumPy K-Means++ & Silhouette fallback
│       └── tests/test_model.py                          # 1 unit test
├── scripts/
│   ├── run_all_tests.py                                 # Subprocess test runner for all 11 projects (pytest or unittest)
│   └── security_scan.py                                 # General-regex security & privacy scanner across 146 files
└── shared-resources/
    └── unassigned-datasets/
        ├── CarPrice_dataset.csv                         # Unassigned dataset (205 rows × 26 columns)
        ├── README.md                                    # Documentation explaining why no synthetic projects were created
        └── optimized_waste_management_data.csv          # Unassigned dataset (1,461 rows × 8 columns)
```

### 6.2 Root Governance and Documentation Files

Each root file serves a specific governance role:
- **README.md:** Primary entry page with educational/security disclaimer, 11-project index table, 4-panel visual gallery, installation & verification commands, safe subshell `(cd ... && ...)` launch commands, and license status notice.
- **ARCHITECTURE.md:** Summarizes the monorepo philosophy, the three hybrid interface patterns (FastAPI+CLI, CLI-First+FastAPI, Streamlit+CLI), per-project directory layering, data/persistence standards, and security controls.
- **CHANGELOG.md:** Records both the `v2.0.0` engineering transformation and the earlier `v1` extraction bug fixes and security sanitizations.
- **CONTRIBUTING.md:** Defines 5 contribution rules (keep projects self-contained, never alter `learning-archive/`, include unit tests, run `run_all_tests.py` and `security_scan.py`, and never commit `.env`, `.db`, or `qr.jpeg`).
- **DEPLOYMENT.md:** Distinguishes local execution (mandatory for Projects 01, 02, and 06) from optional public hosting on Streamlit Community Cloud or Hugging Face Spaces (suitable only for the read-only analytics/ML dashboards in Projects 07–11).
- **DEVELOPMENT.md:** Quickstart developer setup targeting Python 3.11+ and the four root verification commands (`compileall`, `security_scan.py`, `run_all_tests.py`, `ruff check`).
- **LINKEDIN_PROJECT_DESCRIPTIONS.md:** 11 portfolio showcase posts written at the Phase 1 (v1) CLI milestone. (As noted in Section 4.4 `D-08`, these posts reference the v1 class names prior to the v2.0.0 FastAPI/SQLite/Streamlit upgrades.)
- **PROJECT_AUDIT.md:** Complete cell-by-cell audit of the original 22 files in `Python.zip`, documenting every bug discovered and the rationale for extracting 11 projects while archiving the rest.
- **PROJECT_INDEX.md:** Traceability matrix mapping Projects 01–11 back to exact original files and cell numbers in `learning-archive/`.
- **QUALITY_AND_TESTING_REPORT.md:** Records the Part 2.1 verification results (11/11 suites passing, 35/35 tests passing, 0 security findings across 146 baseline scanned files (147 including `Repository_Technical_Guide.md`), 0 broken Markdown links) and discloses offline sandbox package constraints.
- **SECURITY.md:** Documents the 7 implemented security controls and educational scope disclaimers.
- **pyproject.toml & requirements.txt:** Configure Ruff linting, Pytest discovery, and consolidated package versions.

### 6.3 Automation Scripts, Reports, and Shared Resources

- **scripts/run_all_tests.py:** Automatically detects whether `pytest` is installed (`importlib.util.find_spec("pytest") is not None`); if available, executes `python -m pytest -q` in each project directory, and otherwise executes `python -m unittest discover -s tests -v`.
- **scripts/security_scan.py:** Scans text files and Jupyter notebooks across the repository for privacy/security risk patterns, plus checks for committed `.env`, `.db`/`.sqlite`/`.sqlite3`, or `qr.jpeg` files.
- **[INITIAL\_REPOSITORY\_ASSESSMENT.md](docs/INITIAL_REPOSITORY_ASSESSMENT.md), [GITHUB\_READINESS\_REPORT.md](docs/GITHUB_READINESS_REPORT.md), and [FILE\_CHANGE\_REPORT.md](docs/FILE_CHANGE_REPORT.md):** Provide an auditable engineering trail of all bugs identified, files added/modified/removed, and security remediations applied across v2.0.0, Part 2, and Part 2.1.

## 7. Technology Stack

### 7.1 Core Language and Standard Library Modules

The repository targets **Python 3.11+** (using `from __future__ import annotations`, union type syntax `str | Path`, and `zip(..., strict=True)`). It makes extensive use of the Python Standard Library so core domain logic remains lightweight and portable:

| Standard Library Module | Projects Using It | Concrete Implementation Role in Repository |
| :--- | :--- | :--- |
| `sqlite3` | 01, 03, 04, 05, 06 | Relational database engine with `sqlite3.Row` dictionary-like row factories, context-managed transactions (`with self._conn:`), `executescript()` DDL initialization, and parameterized `?` queries. |
| `decimal` (`Decimal`, `ROUND_HALF_UP`, `InvalidOperation`) | 01, 04 | Exact base-10 monetary arithmetic quantized to `Decimal("0.01")` in `to_money()` (Project 01) and `_money()` (Project 04) to prevent IEEE 754 floating-point rounding drift on balances, transfers, interest, GST, and discounts. |
| `hashlib`, `hmac`, `secrets` | 01, 02, 06 | `hashlib.pbkdf2_hmac("sha256", ..., 260_000)` and `secrets.token_hex(16)` for password key derivation (Project 01); `hashlib.sha256()` for exact duplicate file detection (Project 02) and legacy password migration (Project 01); `hmac.compare_digest()` for timing-safe password and `X-API-Key` comparisons (Projects 01 & 06). |
| `pathlib` (`Path`) | 01–11, `scripts/` | Cross-platform filesystem path resolution, `.resolve()` path traversal sandboxing (Project 02), directory creation (`mkdir(parents=True, exist_ok=True)`), and file reading/writing. |
| `dataclasses` (`@dataclass(frozen=True)`) | 01, 02, 03, 04, 05, 06, 10 | Immutable value objects for domain records (`AccountRecord`, `TransactionRecord`, `FileInfo`, `RideRecord`, `BillBreakdown`, `RoundResult`, `Student`) and mutable internal tree nodes (`_Node` in Project 10). |
| `zipfile` & `shutil` | 02, 06 | `zipfile.ZipFile(..., compression=zipfile.ZIP_DEFLATED)` for workspace backup and safe member-by-member extraction (Project 02); `shutil.move()` (Project 02) and `shutil.copy2()` for SQLite file backups (Project 06). |
| `json`, `csv`, `io` | 02–11, `scripts/` | JSONL audit logging (Project 02), JSON array serialization in SQLite columns (Projects 04, 05), analytical/ML report export (Projects 07–11), and in-memory `io.StringIO` + `csv.DictWriter`/`DictReader` student import/export (Project 06). |
| `argparse` | 01, 02, 03, 04, 05, 06, 10 | Command-line flag parsing across headless CLI entry points (`main.py`). |
| `random` (`random.Random`) | 05 | Instance-scoped pseudorandom number generator (`self._rng = random.Random(seed)`) enabling deterministic unit testing of betting game outcomes without polluting global RNG state. |
| `unittest` & `tempfile` | 01–11 | Self-contained automated unit test suites (`unittest.TestCase`) with `tempfile.TemporaryDirectory()` filesystem isolation. |
| `tkinter` (`tk`, `messagebox`) | 05, 06 | Legacy desktop GUI windows (`src/gui.py`), imported lazily inside `launch_gui()` so headless CLI and CI runs never require an X11/Wayland display server. |

### 7.2 Third-Party Frameworks and Libraries

As declared in :

| Package & Version Constraint | Projects Using It | Architectural Role |
| :--- | :--- | :--- |
| `fastapi>=0.110.0,<1.0.0` | 01, 02, 03, 04, 05, 06 | REST API routing (`@app.get`, `@app.post`), dependency injection (`Depends(require_api_key)`), header extraction (`Header`), HTTP error responses (`HTTPException`), and single-page HTML dashboard serving (`HTMLResponse`, `PlainTextResponse`, `FileResponse`). |
| `uvicorn>=0.29.0,<1.0.0` | 01, 02, 03, 04, 05, 06 | ASGI web server used to launch `web_app:app`. |
| `pydantic` (bundled with FastAPI) | 01, 03, 04, 05, 06 | `BaseModel` request body parsing, type coercion, and default field validation on POST endpoints. |
| `reportlab>=4.0.0,<5.0.0` | 06 | Programmatic PDF document generation (`reportlab.pdfgen.canvas.Canvas`, `letter` page size) for formatted student performance reports (`outputs/student_report.pdf`). |
| `pandas>=2.0.0,<3.0.0` | 07, 08, 09, 10, 11 | CSV ingestion (`pd.read_csv`), missing-value imputation (`dropna`, `fillna`), deduplication (`drop_duplicates`), grouping (`groupby`), and tabular export (`to_csv`). |
| `numpy>=1.24.0,<3.0.0` | 07, 08, 09, 10, 11 | Vectorized numerical arrays, linear algebra (`np.linalg.lstsq`, `np.linalg.solve`, `np.linalg.norm`), and pure-NumPy fallback ML estimators (`fallback_ols.py`, `fallback_tree.py`, `fallback_kmeans.py`). |
| `matplotlib>=3.7.0,<4.0.0` | 07, 08, 09, 10, 11 | Headless figure rendering (`matplotlib.use("Agg")` in batch pipelines) and interactive figure embedding (`st.pyplot(fig)`) at 150 DPI. |
| `seaborn>=0.13.0,<1.0.0` | 07, 08, 09, 10, 11 | Statistical plots (`sns.barplot`, `sns.boxplot`, `sns.histplot`, `sns.heatmap`, `sns.scatterplot`) with explicit `hue=` assignment for Seaborn 0.13/0.14+ compatibility. |
| `scikit-learn>=1.3.0,<2.0.0` | 09, 10, 11 | Primary ML library (`StandardScaler`, `train_test_split`, `LinearRegression`, `Ridge`, `RandomForestRegressor`, `DecisionTreeClassifier`, `KMeans`, `silhouette_score`). |
| `streamlit>=1.32.0,<2.0.0` | 07, 08, 09, 10, 11 | Interactive data analytics and ML web dashboards (`app.py`) with `@st.cache_data`, `@st.cache_resource`, sidebar filters, tabs, and download buttons. |
| `pytest>=8.0.0,<9.0.0` & `ruff>=0.4.0,<1.0.0` | Repository-wide (`CI` & local dev) | Test discovery/execution and fast Python static analysis/linting. |

### 7.3 Optional Dependencies and Fallback Engines

A standout engineering decision in this repository is **graceful degradation across constrained environments**:
1. **ML Fallback Engines (Projects 09, 10, 11):** Each ML project attempts to import `scikit-learn` inside a `try ... except ImportError:` block. If `scikit-learn` is installed (such as in GitHub Actions CI or a full local virtual environment), `backend_used` is set to `"scikit-learn"`. If `scikit-learn` is absent (such as in the offline verification sandbox), it automatically switches to a mathematical NumPy implementation (`"numpy-ols-fallback"`, `"numpy-cart-fallback"`, or `"numpy-kmeans-fallback"`) and records the exact backend string in the output JSON report so metrics are never misrepresented.
2. **Test Runner Fallback ():** Checks `importlib.util.find_spec("pytest")`; runs `pytest` when installed and falls back to Python's built-in `unittest discover` when `pytest` is absent.
3. **Optional MySQL Driver (Project 06):** `mysql-connector-python>=8.3.0` is imported lazily inside `StudentDatabase._connect()` only when `backend="mysql"` is requested; default `backend="sqlite"` runs with zero external database drivers.
4. **Optional QR Image Libraries (Project 04):** `qrcode>=7.4` and `Pillow>=10.0` are listed as optional extras in `projects/04-restaurant-billing-and-qr-payment/requirements.txt` (reflecting the original notebook's QR image popup), while the core POS billing engine (`src/billing.py`) generates standard `upi://pay` URIs using only the Python standard library (`urllib.parse.quote`).

## 8. All 11 Project Documentation Chapters

Each project below is documented from direct source-code inspection using the standardized 16-part engineering template (Sections `6.1` through `6.16` of the specification).

### 8.1 Project 01 — OOP Banking Management System



#### 8.1.1 Project Identity
- **Project Number:** `01`
- **Official Project Name:** OOP Banking Management System
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from ,  (Cells 3–13), and  (Cell 66 ATM 3-attempt PIN lockout loop).
- **Purpose:** Provide a multi-account, SQLite-persisted banking ledger demonstrating encapsulated domain modeling, base-10 financial precision (`Decimal`), cryptographic password key derivation (`PBKDF2-HMAC-SHA256`), account lockout policies, atomic account-to-account transfers, and API-key-protected REST endpoints.
- **Problem Statement:** Early banking exercises (`bank.py`) stored plaintext passwords in memory, used binary floating-point numbers (`float`) susceptible to rounding errors, supported only a single in-memory user, and lacked transaction audit logs or brute-force lockout protection.
- **Project Category:** Category A — Standalone & Transactional Web Application
- **Application Type:** Hybrid FastAPI Web Dashboard (`web_app.py`) + Headless CLI (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0` + Part 2.1 Security Hardening; 9/9 unit tests passing).

#### 8.1.2 Features
- **Core Features (Implemented in `src/bank.py`, `main.py`, and `web_app.py`):**
  - Sequential account number generation (`ACC-1001`, `ACC-1002`, ...) with `SAVINGS` (`4.5%` APY / `Decimal("0.045")`) and `CHECKING` (`0.5%` APY / `Decimal("0.005")`) account types.
  - Exact monetary quantization to 2 decimal places (`Decimal("0.01")`) using `ROUND_HALF_UP` via `to_money()`.
  - Per-account 16-byte random salt (`secrets.token_hex(16)`) and **PBKDF2-HMAC-SHA256** key derivation (`260,000` iterations) formatted as `pbkdf2_sha256$260000$<hex_dk>`.
  - Automatic transparent migration of legacy salted SHA-256 hashes (`sha256(f"{salt}:{password}")`) to PBKDF2-HMAC-SHA256 upon successful authentication (`_verify_password()` returning `(True, True)`).
  - Brute-force lockout after `MAX_FAILED_ATTEMPTS = 3` consecutive failed password checks (`is_locked = 1`), blocking further authentication, deposits, withdrawals, or incoming transfers.
  - Deposits (`deposit()`), authenticated withdrawals with overdraft protection (`withdraw()`), atomic two-account transfers (`transfer()`), and monthly interest accrual (`apply_monthly_interest()`).
  - Searchable transaction ledger (`get_transactions(account_number, query)`) filtering across `tx_type`, `note`, and `counterparty`, plus formatted plain-text statement generation (`format_statement()`).
  - Single-page dark-mode FastAPI dashboard (`web_app.py`) protected by an `X-API-Key` header dependency (`require_api_key`).
- **Optional / Environment-Configurable Functionality:**
  - `BANK_DB_PATH` environment variable overrides the default SQLite file path (`projects/01-oop-banking-system/data/banking.db`).
  - `BANK_API_TOKEN` environment variable overrides the default local demo API key (`local-bank-demo-key`).

#### 8.1.3 Technology Stack
| Library / Module | Purpose in Project 01 |
| :--- | :--- |
| `sqlite3` (stdlib) | Persistent storage for `accounts` and `transactions` tables with `sqlite3.Row` access and transactional context managers (`with self._conn:`). |
| `decimal` (stdlib) | `Decimal`, `ROUND_HALF_UP`, and `InvalidOperation` for exact currency math without binary floating-point drift. |
| `hashlib`, `hmac`, `secrets` (stdlib) | `pbkdf2_hmac("sha256", ..., 260_000)` password hashing, `token_hex(16)` salt generation, and `compare_digest()` timing-attack-resistant verification for both passwords and `X-API-Key` tokens. |
| `dataclasses` (stdlib) | `@dataclass(frozen=True)` immutable value objects (`AccountRecord`, `TransactionRecord`). |
| `fastapi` & `uvicorn` | Web server, REST API endpoints (`/api/dashboard`, `/api/accounts`, `/api/deposit`, `/api/withdraw`, `/api/transfer`, `/api/interest/{account_number}`, `/api/statement/{account_number}`), and `Depends(require_api_key)` header guard. |
| `pydantic` | Request payload schemas (`CreateAccountRequest`, `DepositRequest`, `WithdrawRequest`, `TransferRequest`). |

#### 8.1.4 Directory Structure
```text
projects/01-oop-banking-system/
├── README.md                  # Project overview, screenshot embed, and run commands
├── main.py                    # CLI entry point (--demo, --statement <ACC-XXXX>)
├── requirements.txt           # fastapi>=0.110.0, uvicorn>=0.29.0
├── screenshots/
│   └── dashboard.png          # Verified browser screenshot of the FastAPI dashboard
├── src/
│   ├── __init__.py            # Package marker
│   └── bank.py                # Core domain & SQLite persistence (BankingService, records, exceptions)
├── tests/
│   └── test_bank.py           # 9 unit tests covering CRUD, Decimal math, lockout, PBKDF2, and API auth
└── web_app.py                 # FastAPI application, X-API-Key dependency, and embedded HTML/JS UI
```
*(Note: `data/banking.db` and `outputs/demo_banking.db` are created dynamically at runtime and excluded from Git via `.gitignore`.)*

#### 8.1.5 Architecture
```mermaid
flowchart LR
    subgraph Clients["User Interfaces"]
        CLI["CLI Runner (main.py)<br/>--demo / --statement"]
        BROWSER["Browser SPA (DASHBOARD_HTML)<br/>Fetch JS + X-API-Key Header"]
    end

    subgraph WebLayer["FastAPI Layer (web_app.py)"]
        GUARD["require_api_key()<br/>hmac.compare_digest(X-API-Key, API_TOKEN)"]
        ROUTES["REST Endpoints<br/>GET /api/dashboard<br/>POST /api/accounts, /deposit, /withdraw, /transfer<br/>POST /api/interest/{acc}<br/>GET /api/statement/{acc}"]
    end

    subgraph DomainLayer["Domain & Service Layer (src/bank.py)"]
        SVC["BankingService"]
        KDF["PBKDF2-HMAC-SHA256 (260k iters)<br/>+ Legacy SHA-256 Migration"]
        DEC["to_money() Decimal(0.01)<br/>ROUND_HALF_UP"]
        MODELS["AccountRecord / TransactionRecord<br/>@dataclass(frozen=True)"]
    end

    subgraph Storage["Persistence (SQLite3)"]
        DB[("banking.db / demo_banking.db / :memory:<br/>Tables: accounts, transactions")]
    end

    CLI --> SVC
    BROWSER -->|"HTTP + X-API-Key"| GUARD --> ROUTES --> SVC
    SVC --> KDF
    SVC --> DEC
    SVC --> MODELS
    SVC <-->|"Parameterized SQL (?)"| DB
```

#### 8.1.6 Execution Workflow
1. **Service Initialization:** When `BankingService(db_path)` is instantiated (either by `main.py` with `outputs/demo_banking.db`, by `web_app.py` with `BANK_DB_PATH` / `data/banking.db`, or by `test_bank.py` with `":memory:"`), `__init__()` creates parent directories if needed, opens a SQLite connection with `check_same_thread=False` and `row_factory = sqlite3.Row`, and executes `_init_schema()` to create the `accounts` and `transactions` tables.
2. **Demo Data Seeding:** `seed_demo_data()` checks if `list_accounts()` is non-empty; if empty, it creates 3 accounts (`ACC-1001` Aarav Patel `SAVINGS` Rs. 25,000.00; `ACC-1002` Priya Nair `CHECKING` Rs. 14,500.00; `ACC-1003` Rohan Mehta `SAVINGS` Rs. 42,000.00), records a Rs. 5,000.00 deposit on `ACC-1001`, executes an atomic Rs. 3,500.00 transfer from `ACC-1001` to `ACC-1002`, and posts monthly interest to `ACC-1001` and `ACC-1003`.
3. **Authentication & Lockout Flow:** On `authenticate(account_number, password)` (invoked directly or inside `withdraw()` and `transfer()`), the service fetches the account row, raises `KeyError` if missing or `AccountLockedError` if `is_locked == 1`, and calls `_verify_password(password, salt, password_hash)`.
   - If valid and `needs_rehash` is `True` (legacy SHA-256 hash or `< 260,000` iterations), it computes a new `pbkdf2_sha256$260000$...` hash and updates `failed_attempts = 0, password_hash = ?`.
   - If invalid, it increments `failed_attempts`. When `attempts >= 3`, it sets `is_locked = 1` in SQLite and raises `AccountLockedError`; otherwise it raises `AuthenticationError`.
4. **Atomic Financial Mutation:** In `deposit()`, `withdraw()`, `transfer()`, and `apply_monthly_interest()`, amounts are converted via `to_money()`, validated against business constraints (`> 0.00`, unlocked account, sufficient balance), and committed inside a `with self._conn:` transaction block that updates `accounts.balance` and appends one (or two, for transfers) audit row(s) to `transactions` via `_record_tx()`.

#### 8.1.7 Python Concepts Demonstrated
- **Custom Exception Hierarchies (`src/bank.py` lines 29–39):**
  - *Beginner explanation:* Custom exceptions give specific names to different failure causes (like a wrong password vs. an empty bank account) so callers can handle each case appropriately.
  - *Technical explanation:* `AuthenticationError(PermissionError)` and `AccountLockedError(PermissionError)` inherit from built-in `PermissionError`, while `InsufficientFundsError(ValueError)` inherits from `ValueError`. In `web_app.py`, FastAPI route handlers catch these specific tuples and translate them into `HTTPException(status_code=400, detail=str(exc))`.
- **Immutable Dataclasses (`@dataclass(frozen=True)` in `src/bank.py` lines 50–71):**
  - *Beginner explanation:* A `frozen=True` dataclass acts like a read-only record; once an account snapshot is returned from the database, outer code cannot accidentally change its `balance` attribute in memory without going through the database service.
  - *Technical explanation:* `AccountRecord` and `TransactionRecord` store typed domain attributes (`Decimal` for `balance`, `interest_rate`, `amount`, `balance_after`; `bool` for `is_locked`) converted from raw SQLite `TEXT`/`INTEGER` columns by `_row_to_account()`.
- **Context Manager Protocol (`__enter__` / `__exit__` in `src/bank.py` lines 123–129):**
  - Allows `with BankingService(DEMO_DB) as svc:` in `main.py` to guarantee `self._conn.close()` is called when the block exits.

#### 8.1.8 Important Source-Code Walkthrough
- **projects/01-oop-banking-system/src/bank.py:**
  - `to_money(value)` (lines 41–47): Converts `value` to `str` first before passing to `Decimal(str(value))`—avoiding binary float representation artifacts—and quantizes to `TWO_PLACES = Decimal("0.01")` with `ROUND_HALF_UP`.
  - `BankingService._hash_password(cls, password: str, salt: str) -> str` (lines 133–142) and `_verify_password(cls, password: str, salt: str, stored_hash: str) -> tuple[bool, bool]` (lines 144–162): Implements the PBKDF2-HMAC-SHA256 derivation and dual-format verification.
  - `BankingService.transfer(...)` (lines 321–354): Validates `from_account.strip() != to_account.strip()`, authenticates `from_account`, verifies neither account is locked and `amt <= src.balance`, computes `src_new` and `dst_new`, and executes two `UPDATE accounts` statements plus two `_record_tx()` inserts (`TRANSFER_OUT` and `TRANSFER_IN`) inside a single `with self._conn:` atomic transaction.
  - `BankingService.apply_monthly_interest(self, account_number: str) -> Decimal` (lines 356–366): Computes `(acc.balance * acc.interest_rate / Decimal("12")).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)`. For a `SAVINGS` account (`0.045` APY) with balance `1000.00`, monthly interest is `1000.00 * 0.045 / 12 = 3.75`.
- **projects/01-oop-banking-system/web_app.py:**
  - `require_api_key(x_api_key: Optional[str] = Header(default=None))` (lines 25–27): Rejects requests lacking a matching `X-API-Key` header using `hmac.compare_digest(x_api_key, API_TOKEN)` with HTTP `401`.
- **projects/01-oop-banking-system/main.py:**
  - `run_demo()` (lines 13–21) and `main()` (lines 24–35): Supports `--demo` and `--statement <ACC_NUMBER>`.

#### 8.1.9 Database Documentation
- **Database Engine:** SQLite 3 (`data/banking.db` in web mode, `outputs/demo_banking.db` in CLI `--demo` mode, `:memory:` in unit tests).
- **Monetary Storage Strategy:** Monetary values (`balance`, `interest_rate`, `amount`, `balance_after`) are stored as exact base-10 strings in SQLite `TEXT` columns and parsed back into `Decimal` objects on read so SQLite never converts currency to 64-bit IEEE 754 `REAL` floats.

```mermaid
erDiagram
    ACCOUNTS ||--o{ TRANSACTIONS : "records_activity_for"
    ACCOUNTS {
        TEXT account_number PK "e.g. ACC-1001"
        TEXT holder_name "NOT NULL"
        TEXT email "NOT NULL (lowercased)"
        TEXT account_type "SAVINGS | CHECKING"
        TEXT salt "32-char hex (16 random bytes)"
        TEXT password_hash "pbkdf2_sha256$260000$<hex>"
        TEXT balance "Decimal string e.g. 25000.00"
        TEXT interest_rate "Decimal string 0.045 or 0.005"
        INTEGER failed_attempts "DEFAULT 0"
        INTEGER is_locked "0 or 1 (DEFAULT 0)"
        TEXT created_at "YYYY-MM-DD HH:MM:SS"
    }
    TRANSACTIONS {
        INTEGER tx_id PK "AUTOINCREMENT"
        TEXT account_number FK "REFERENCES accounts(account_number)"
        TEXT tx_type "OPENING_DEPOSIT | DEPOSIT | WITHDRAWAL | TRANSFER_OUT | TRANSFER_IN | INTEREST"
        TEXT amount "Decimal string"
        TEXT balance_after "Decimal string"
        TEXT counterparty "DEFAULT '' (target/source ACC-XXXX)"
        TEXT note "DEFAULT ''"
        TEXT created_at "YYYY-MM-DD HH:MM:SS"
    }
```

#### 8.1.10 API Documentation
All `/api/*` routes in  require the header `X-API-Key: local-bank-demo-key` (or the value of `BANK_API_TOKEN`) and return `401 Unauthorized` if missing or invalid:

| Method | Endpoint Path | Auth Guard | Query / Path / Body Parameters | Success Response (`200 OK`) | Error Responses |
| :---: | :--- | :---: | :--- | :--- | :--- |
| `GET` | `/` | None | None | `HTMLResponse` containing `DASHBOARD_HTML` SPA | — |
| `GET` | `/api/dashboard` | `X-API-Key` | Query: `account: Optional[str] = None`, `q: str = ""` | JSON: `{"summary": {...}, "accounts": [...], "transactions": [...]}` (up to 25 most recent matching transactions) | `401 Unauthorized` |
| `POST` | `/api/accounts` | `X-API-Key` | Body (`CreateAccountRequest`): `holder_name`, `email`, `password`, `account_type="SAVINGS"`, `initial_deposit="0.00"` | JSON: `{"status": "created", "account_number": "ACC-...", "balance": "..."}` | `400 Bad Request` (`ValueError`), `401` |
| `POST` | `/api/deposit` | `X-API-Key` | Body (`DepositRequest`): `account_number`, `amount`, `note="Web deposit"` | JSON: `{"status": "ok", "balance": "..."}` | `400 Bad Request` (`ValueError`, `KeyError`, `AccountLockedError`), `401` |
| `POST` | `/api/withdraw` | `X-API-Key` | Body (`WithdrawRequest`): `account_number`, `password`, `amount`, `note="Web withdrawal"` | JSON: `{"status": "ok", "balance": "..."}` | `400 Bad Request` (includes `AuthenticationError`, `InsufficientFundsError`), `401` |
| `POST` | `/api/transfer` | `X-API-Key` | Body (`TransferRequest`): `from_account`, `password`, `to_account`, `amount`, `note="Web transfer"` | JSON: `{"status": "ok", "from_balance": "...", "to_balance": "..."}` | `400 Bad Request`, `401` |
| `POST` | `/api/interest/{account_number}` | `X-API-Key` | Path: `account_number: str` | JSON: `{"status": "ok", "interest_credited": "..."}` | `404 Not Found` (`KeyError`), `401` |
| `GET` | `/api/statement/{account_number}` | `X-API-Key` | Path: `account_number: str` | `PlainTextResponse`: Formatted 74-column tabular account statement | `404 Not Found` (`KeyError`), `401` |

#### 8.1.11 Installation and Execution
```bash
# 1. From repository root (recommended subshell execution)
(cd projects/01-oop-banking-system && python main.py --demo)

# 2. Print statement for a specific account from data/banking.db
(cd projects/01-oop-banking-system && python main.py --statement ACC-1001)

# 3. Launch FastAPI Web Dashboard on http://127.0.0.1:8000
(cd projects/01-oop-banking-system && uvicorn web_app:app --reload)

# 4. Fetch plain-text statement via authenticated curl while web_app is running
curl -H "X-API-Key: local-bank-demo-key" http://127.0.0.1:8000/api/statement/ACC-1001
```

#### 8.1.12 Testing
- **Test File:**  (`TestBankingService(unittest.TestCase)`)
- **Verified Test Cases (9/9 Passing in 1.890s on 2026-11-29):**
  1. `test_deposit_and_decimal_precision`: Verifies `1000.00 + 100.15 == Decimal("1100.15")`.
  2. `test_withdraw_with_auth_and_overdraft_protection`: Verifies valid withdrawal (`1000.00 - 250.50 == 749.50`) and asserts `InsufficientFundsError` on `9999.00`.
  3. `test_atomic_account_transfer`: Transfers `300.00` from `a1` to `a2` and verifies both balances (`700.00` and `800.00`).
  4. `test_self_transfer_rejected`: Asserts `ValueError` when `from_account == to_account`.
  5. `test_account_locks_after_three_failed_attempts`: Asserts `AuthenticationError` on attempts 1 and 2, `AccountLockedError` on attempt 3, and `is_locked == True`.
  6. `test_monthly_interest_and_statement`: Credits monthly interest on Rs. 1,000.00 at 4.5% APY (`Decimal("3.75")`) and checks `format_statement()` output.
  7. `test_invalid_inputs_rejected`: Asserts `ValueError` on negative deposit (`-10`), empty name (`""`), and malformed email (`"invalid-email"`).
  8. `test_pbkdf2_hash_format_and_legacy_migration`: Verifies `pbkdf2_sha256$260000$` prefix, downgrades row to legacy `sha256(f"{salt}:pass1234")`, authenticates, and verifies automatic in-place upgrade back to `pbkdf2_sha256$260000$`.
  9. `test_api_auth_guard_rejects_unauthenticated`: Tests `require_api_key(None)` (`401`), `require_api_key("wrong-key")` (`401`), and `require_api_key(API_TOKEN)` (`None`).
- **Known Testing Gaps:** HTTP route handlers (`api_create_account`, `api_transfer`, etc.) are not tested via `fastapi.testclient.TestClient`; instead, the underlying `BankingService` methods and `require_api_key` guard are unit-tested directly.

#### 8.1.13 Security
- **Implemented Controls:** PBKDF2-HMAC-SHA256 (`260,000` iterations) with 16-byte CSPRNG salt (`secrets.token_hex(16)`), constant-time digest comparison (`hmac.compare_digest`), 3-strike account lockout persisted in SQLite, parameterized SQL (`?`), and `X-API-Key` endpoint protection.
- **Limitations:** In `web_app.py`, the embedded HTML dashboard includes `'X-API-Key': 'local-bank-demo-key'` inside client-side JavaScript so the local demo works out of the box, and clicking the `<a href="/api/statement/...">` anchor link directly in a browser does not send the `X-API-Key` header. As stated in `SECURITY.md`, this is strictly a local educational demo and must not be deployed publicly without session/JWT auth and HTTPS.

#### 8.1.14 Limitations and Future Improvements
- **Current Limitations:** Account number generation uses `SELECT COUNT(*) FROM accounts` (`seq = count + 1001`), which assumes rows are never deleted from `accounts`; locked accounts require direct SQLite administrative intervention to unlock; no UI form is exposed in `DASHBOARD_HTML` for `/api/accounts` or `/api/withdraw` (though the REST endpoints exist).
- **Proposed Future Enhancements:** Add an administrative unlock endpoint, add account-creation and withdrawal modals to `DASHBOARD_HTML`, and replace the static `X-API-Key` demo token with per-user OAuth2/JWT bearer sessions.

#### 8.1.15 Learning Outcomes
- Replacing binary floating-point currency math with `decimal.Decimal` and `ROUND_HALF_UP`.
- Implementing NIST/OWASP-aligned password key derivation (`hashlib.pbkdf2_hmac`) and zero-downtime legacy hash migration.
- Coordinating multi-statement SQLite transactions (`with self._conn:`) for double-entry account transfers.

#### 8.1.16 Interview Preparation (Project 01)
1. **Q (Beginner): Why does Project 01 store balances as `TEXT` in SQLite and use `decimal.Decimal` in Python instead of `float`?**
   - **A:** Binary floating-point numbers (`float`) cannot represent base-10 fractions like `0.1` or `0.01` exactly (for example, `0.1 + 0.2 == 0.30000000000000004`). In `src/bank.py`, `to_money()` converts inputs via `Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)` and persists them as exact decimal strings in SQLite `TEXT` columns, eliminating rounding drift across deposits, transfers, and monthly interest calculations.
2. **Q (Intermediate): How does `BankingService._verify_password()` handle legacy SHA-256 password hashes without forcing users to reset their passwords?**
   - **A:** `_verify_password()` inspects whether `stored_hash.startswith("pbkdf2_sha256$")`. If it does not, it computes the legacy digest `hashlib.sha256(f"{salt}:{password}".encode("utf-8")).hexdigest()`, compares it with `hmac.compare_digest()`, and returns `(is_valid, True)` where `needs_rehash=True`. When `authenticate()` sees `is_valid and needs_rehash`, it immediately derives a `260,000`-iteration PBKDF2-HMAC-SHA256 hash using the account's salt and updates `accounts.password_hash` in SQLite.
3. **Q (Architecture & Security): Why is `hmac.compare_digest()` used in both `_verify_password()` and `require_api_key()` instead of the standard `==` operator?**
   - **A:** Standard string equality (`==`) short-circuits on the first mismatched byte, leaking timing information that can be exploited in side-channel timing attacks. `hmac.compare_digest(a, b)` executes in constant time proportional to string length when lengths match.

### 8.2 Project 02 — Workspace CLI File Manager



#### 8.2.1 Project Identity
- **Project Number:** `02`
- **Official Project Name:** Workspace CLI File Manager & Storage Explorer
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (and its nbformat JSON duplicate ) and  (Cells 27–29).
- **Purpose:** Provide a path-sandboxed file-management engine, CLI automation tool, and FastAPI storage explorer capable of browsing directories, categorizing extensions, detecting exact SHA-256 duplicates, performing dry-run batch renames, safely previewing UTF-8 text files, creating/restoring ZIP backups, and recording JSONL audit logs.
- **Problem Statement:** The original `FileManager` class in `my2.py` operated only on a single hardcoded filename via interactive `input()` prompts, lacked path traversal checks, had opaque method names (`ar`, `action`), could overwrite files silently, and lacked directory-level analytics or backup capabilities.
- **Project Category:** Category A — CLI-First Utility + Web Storage Explorer
- **Application Type:** `argparse` CLI (`main.py`) + FastAPI Web Explorer (`web_app.py`)
- **Current Implementation Status:** Completed (`v2.0.0`; 5/5 unit tests passing).

#### 8.2.2 Features
- **Core Features (Implemented in `src/file_manager.py`, `main.py`, and `web_app.py`):**
  - Root-anchored workspace sandboxing via `_safe_path(rel_path)`, blocking any relative path (`../escape.txt`) or symlink that resolves outside `self.root` with `PermissionError`.
  - Recursive and non-recursive directory browsing (`browse(subdir, recursive)`) returning immutable `FileInfo` records with normalized forward-slash relative paths, file size in bytes, modification timestamps, and automatic category classification (`Code`, `Data`, `Documents`, `Images`, `Archives`, `Other`).
  - Multi-criteria file search (`search(query, extension, min_bytes)`).
  - Safe file creation (`create_file(rel_path, content, overwrite=False)`) and move/rename (`rename_or_move(src_rel, dst_rel, overwrite=False)`) that raise `FileExistsError` unless `overwrite=True` is explicitly passed.
  - Safe file deletion (`delete_file(rel_path)`).
  - Dry-run and live batch prefix renaming (`batch_add_prefix(extension, prefix, dry_run=True)`), skipping files that already start with `prefix` and checking for target filename collisions before renaming.
  - Content-based duplicate detection (`find_duplicates()`) using full-file SHA-256 digests (`hashlib.sha256(p.read_bytes()).hexdigest()`).
  - Storage analytics (`storage_analytics()`) aggregating total files, total bytes, duplicate group counts, per-category file counts and byte totals, and the top 5 largest files.
  - Binary-safe text preview (`preview_text(rel_path, max_lines=30)`) reading up to `16,384` bytes, rejecting binary files containing null bytes (`b"\x00"`), and decoding UTF-8 with `errors="replace"`.
  - Deflated ZIP workspace backup (`backup_workspace(backup_zip)`) and sandboxed restoration (`restore_backup(backup_zip, target_subdir="restored")`).
  - Append-only JSON Lines (`operations.jsonl`) audit logging (`_log()` and `read_logs(limit=20)`).
- **Optional Functionality:**
  - FastAPI web explorer (`web_app.py`) for visual inspection of storage KPIs, file tables, UTF-8 text previews, and SHA-256 duplicate groups (CLI requires Python standard library only).

#### 8.2.3 Technology Stack
| Library / Module | Purpose in Project 02 |
| :--- | :--- |
| `pathlib` (stdlib) | Canonical path resolution (`Path.resolve()`), containment checks (`self.root not in candidate.parents`), `rglob("*")`, `iterdir()`, `stat()`, and `relative_to()`. |
| `hashlib` (stdlib) | SHA-256 file content hashing (`hashlib.sha256()`) for exact duplicate detection across subdirectories. |
| `zipfile` & `shutil` (stdlib) | `ZipFile` with `ZIP_DEFLATED` compression for backup/restore and `shutil.move()` for cross-directory moves. |
| `collections.defaultdict` (stdlib) | Grouping file paths by SHA-256 digest and aggregating per-category counts and byte sizes. |
| `json` & `argparse` (stdlib) | Appending/reading `.jsonl` operation logs and parsing CLI flags (`--root`, `--demo`, `--analytics`, `--duplicates`, `--search`). |
| `fastapi` & `uvicorn` | Serving `/api/overview`, `/api/preview`, and the web storage explorer (`GET /`). |

#### 8.2.4 Directory Structure
```text
projects/02-cli-file-manager/
├── README.md                              # Project documentation & usage guide
├── data/
│   └── sample_notes.txt                   # Default 3-line sample text file for CLI browsing
├── main.py                                # CLI-first entry point
├── outputs/
│   ├── demo_notes.txt                     # Historical v1 demo output text file
│   ├── demo_workspace/                    # Auto-populated demo workspace directory
│   │   ├── notes/{todo.txt, todo_copy.txt}
│   │   ├── reports/summary.md
│   │   └── scripts/helper.py
│   ├── operations.jsonl                   # Append-only JSONL audit log of workspace actions
│   └── workspace_backup.zip               # Generated ZIP backup archive from demo run
├── requirements.txt                       # Optional FastAPI/Uvicorn dependencies for web_app.py
├── screenshots/
│   └── dashboard.png                      # Verified browser screenshot of the Web Storage Explorer
├── src/
│   ├── __init__.py
│   └── file_manager.py                    # WorkspaceFileManager, FileInfo, CATEGORIES, categorize_extension
├── tests/
│   └── test_file_manager.py               # 5 unit tests in isolated TemporaryDirectory
└── web_app.py                             # FastAPI web storage explorer
```

#### 8.2.5 Architecture
```mermaid
flowchart TB
    subgraph EntryPoints["Entry Points"]
        CLI["main.py (argparse CLI)<br/>--root, --demo, --analytics, --duplicates, --search"]
        WEB["web_app.py (FastAPI Explorer)<br/>GET /, GET /api/overview, GET /api/preview"]
    end

    subgraph CoreEngine["WorkspaceFileManager (src/file_manager.py)"]
        SAFE["_safe_path(rel_path)<br/>Path.resolve() + Root Containment Check"]
        OPS["File Operations<br/>create_file() · rename_or_move() · delete_file()<br/>batch_add_prefix(dry_run) · preview_text()"]
        ANL["Discovery & Analytics<br/>browse() · search() · find_duplicates() (SHA-256)<br/>storage_analytics()"]
        BKP["Archive Management<br/>backup_workspace() · restore_backup() (zipfile)"]
        LOG["_log() / read_logs()<br/>Append-only JSONL Logger"]
    end

    subgraph Filesystem["Sandboxed Filesystem & Audit Artifacts"]
        ROOT_DIR[("Workspace Root<br/>(data/ or outputs/demo_workspace/)")]
        JSONL[("outputs/operations.jsonl")]
        ZIP[("outputs/workspace_backup.zip")]
    end

    CLI --> CoreEngine
    WEB --> CoreEngine
    OPS --> SAFE
    ANL --> SAFE
    BKP --> SAFE
    SAFE --> ROOT_DIR
    OPS --> LOG --> JSONL
    BKP --> LOG
    BKP <--> ZIP
```

#### 8.2.6 Execution Workflow
1. **Workspace Initialization:** `WorkspaceFileManager(root_dir, log_path)` resolves `self.root = Path(root_dir).resolve()`, creates the directory if missing, and resolves `self.log_path`.
2. **Path Sandboxing (`_safe_path`):** Every public method that touches a file or subdirectory first calls `candidate = (self.root / rel_path).resolve()` and checks `if candidate != self.root and self.root not in candidate.parents:`. If a caller passes `../escape.txt` or `/etc/passwd`, `PermissionError` is raised before any I/O occurs.
3. **File Mutation & Audit Logging:** When `create_file()`, `rename_or_move()`, `delete_file()`, `batch_add_prefix(..., dry_run=False)`, `backup_workspace()`, or `restore_backup()` completes, `_log(action, detail)` appends a JSON object `{"timestamp": "...", "action": "...", "detail": "..."}` to `operations.jsonl`.
4. **Duplicate & Storage Analysis:** `find_duplicates()` iterates over `browse(recursive=True)`, computes `hashlib.sha256(p.read_bytes()).hexdigest()`, groups relative paths by hash in a `defaultdict(list)`, and returns only hash keys with `len(paths) > 1`.

#### 8.2.7 Python Concepts Demonstrated
- **Path Traversal Prevention with `pathlib.Path.resolve()` (`src/file_manager.py` lines 53–57):**
  - *Beginner explanation:* Users might type `../../secret.txt` to break out of a project folder. Calling `.resolve()` turns any relative path into its real full path on disk so the program can verify it still sits inside the allowed workspace folder.
  - *Technical explanation:* `Path.parents` returns an immutable sequence of every ancestor directory of `candidate`. Testing `candidate != self.root and self.root not in candidate.parents` reliably blocks `..` traversal and absolute path overrides across both POSIX and Windows paths.
- **Dictionary & List Comprehensions with `defaultdict` (`src/file_manager.py` lines 142–148):**
  - `return {h: paths for h, paths in by_hash.items() if len(paths) > 1}` filters the `defaultdict(list)` accumulator into a dictionary of duplicate groups in a single readable expression.

#### 8.2.8 Important Source-Code Walkthrough
- **projects/02-cli-file-manager/src/file_manager.py:**
  - `CATEGORIES` & `categorize_extension(ext)` (lines 20–43): Maps 29 extensions across 5 named categories (`Code`, `Data`, `Documents`, `Images`, `Archives`), defaulting unknown extensions to `"Other"`.
  - `batch_add_prefix(self, extension: str, prefix: str, dry_run: bool = True)` (lines 124–140): Normalizes `extension` to start with `.`, searches matching files, skips files already starting with `prefix`, constructs the rename plan `[{"from": ..., "to": ..., "executed": str(not dry_run)}]`, and only performs `src.rename(dst)` when `dry_run=False` (raising `FileExistsError` on collision).
  - `preview_text(self, rel_path: str, max_lines: int = 30)` (lines 167–175): Reads at most 16 KB (`target.read_bytes()[:16384]`), checks `if b"\x00" in raw:` to reject binary files with `ValueError`, and returns the first `max_lines` UTF-8 lines.
  - `restore_backup(self, backup_zip: str | Path, target_subdir: str = "restored")` (lines 185–198): Iterates over `zf.infolist()` and validates every archive entry path via `dest = self._safe_path(Path(target_subdir) / member.filename)` before writing bytes—preventing **"Zip Slip"** arbitrary file overwrite vulnerabilities.

#### 8.2.9 Database Documentation
Project 02 does **not** use a relational database. Instead, it persists operation history in an append-only **JSON Lines (`.jsonl`)** audit file (`outputs/operations.jsonl`) where each line has the schema:
```json
{"timestamp": "2026-11-28 16:20:18", "action": "CREATE", "detail": "notes/todo.txt"}
```
Supported `action` values: `"CREATE"`, `"MOVE"`, `"DELETE"`, `"BATCH_RENAME"`, `"BACKUP"`, and `"RESTORE"`.

#### 8.2.10 API Documentation
Defined in  (operates on `outputs/demo_workspace/`):

| Method | Endpoint Path | Auth Guard | Parameters | Success Response (`200 OK`) | Error Responses |
| :---: | :--- | :---: | :--- | :--- | :--- |
| `GET` | `/` | None | None | `HTMLResponse` (Storage Explorer UI) | — |
| `GET` | `/api/overview` | None | Query: `q: str = ""` | JSON: `{"analytics": {...}, "files": [...], "duplicates": {...}, "logs": [...]}` | — |
| `GET` | `/api/preview` | None | Query: `path: str` (required) | JSON: `{"path": "...", "content": "..."}` | `400 Bad Request` (`FileNotFoundError`, `PermissionError`, `ValueError`) |

#### 8.2.11 Installation and Execution
```bash
# 1. Run non-interactive CLI demo (creates demo_workspace, finds duplicates, dry-runs rename, creates ZIP)
(cd projects/02-cli-file-manager && python main.py --demo)

# 2. Run CLI analytics, duplicate scan, or filename search against a custom root directory
(cd projects/02-cli-file-manager && python main.py --root outputs/demo_workspace --analytics)
(cd projects/02-cli-file-manager && python main.py --root outputs/demo_workspace --duplicates)
(cd projects/02-cli-file-manager && python main.py --root outputs/demo_workspace --search todo)

# 3. Launch FastAPI Web Storage Explorer on http://127.0.0.1:8000
(cd projects/02-cli-file-manager && uvicorn web_app:app --reload)
```

#### 8.2.12 Testing
- **Test File:**  (`TestWorkspaceFileManager(unittest.TestCase)`)
- **Verified Test Cases (5/5 Passing in 0.005s on 2026-11-29):**
  1. `test_create_no_silent_overwrite_and_preview`: Verifies file creation, `FileExistsError` when `overwrite=False`, and `preview_text()`.
  2. `test_path_traversal_blocked`: Asserts `PermissionError` on `create_file("../escape.txt", "bad")`.
  3. `test_duplicate_detection_and_analytics`: Creates two identical files in different folders (`d1.txt`, `sub/d2.txt`) and one distinct file (`code.py`); verifies `len(dups) == 1`, `total_files == 3`, and `duplicate_groups == 1`.
  4. `test_batch_rename_dry_run_vs_execute`: Verifies `dry_run=True` leaves `note.txt` untouched while returning the plan, and `dry_run=False` renames it to `old_note.txt`.
  5. `test_backup_and_restore`: Creates `backup.zip`, restores into `restored/`, verifies `restored/keep.txt` content, and checks `len(read_logs()) >= 2`.
- **Known Testing Gaps:** Binary file rejection (`b"\x00"` in `preview_text()`) and `delete_file()` / `rename_or_move()` do not have dedicated unit test methods in `test_file_manager.py`.

#### 8.2.13 Security
- **Implemented Controls:** Strict workspace root sandboxing (`_safe_path`) across all read, write, move, delete, and ZIP restore operations (blocking both relative `..` traversal and Zip Slip extraction attacks); null-byte detection (`b"\x00"`) preventing binary file dumps in text preview; explicit `overwrite=False` default preventing accidental data destruction; `--dry-run` default on batch renames.
- **Limitations:** `find_duplicates()` reads entire file bytes into memory (`p.read_bytes()`), which is fast for typical workspace text/code files but could consume large memory if pointed at multi-gigabyte media files. As noted in `DEPLOYMENT.md`, Project 02 is a local utility and should not be exposed to untrusted remote network users.

#### 8.2.14 Limitations and Future Improvements
- **Current Limitations:** Full-file `.read_bytes()` hashing in `find_duplicates()`; `web_app.py` is read-only (exposes `/api/overview` and `/api/preview` without web mutation routes).
- **Proposed Future Enhancements:** Stream SHA-256 hashing in 64 KB chunks (`iter(lambda: f.read(65536), b"")`) for large files, and pre-filter duplicate candidates by `size_bytes` before computing SHA-256 digests.

#### 8.2.15 Learning Outcomes
- Enforcing directory sandboxing and Zip Slip protection with `pathlib.Path.resolve()`.
- Designing non-destructive CLI automation with `dry_run=True` previews and JSONL audit trails.

#### 8.2.16 Interview Preparation (Project 02)
1. **Q (Beginner): How does `WorkspaceFileManager` prevent a user from accidentally overwriting an existing file?**
   - **A:** Both `create_file()` and `rename_or_move()` default to `overwrite: bool = False` and check `if target.exists() and not overwrite: raise FileExistsError(...)`. Similarly, `batch_add_prefix()` checks `if dst.exists(): raise FileExistsError(...)` before executing a rename.
2. **Q (Intermediate): How does `restore_backup()` protect against "Zip Slip" vulnerabilities when extracting a `.zip` archive?**
   - **A:** Instead of calling `zf.extractall()`—which in older Python versions or naive wrappers could extract archive members containing `../../` paths outside the target folder—`restore_backup()` iterates over `zf.infolist()` and passes every entry through `dest = self._safe_path(Path(target_subdir) / member.filename)`. If any member attempts to escape `self.root`, `_safe_path()` raises `PermissionError`.
3. **Q (Optimization): If a workspace contained 10,000 files totaling 20 GB, how would you optimize `find_duplicates()`?**
   - **A:** First, group files by `info.size_bytes` from `stat()` and discard any file whose size is unique (since files of different sizes cannot have identical contents). Second, hash only the first 4 KB for files sharing a size, and third, compute the full SHA-256 hash using 64 KB streaming chunks only for files that match on both byte size and 4 KB prefix hash.

### 8.3 Project 03 — Ride-Sharing Management System



#### 8.3.1 Project Identity
- **Project Number:** `03`
- **Official Project Name:** Ride-Sharing Management System
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 14–26: `User`, `Rider`, and `Driver` classes).
- **Purpose:** Simulate a ride-dispatch and fleet-analytics platform with SQLite persistence, phone-number privacy masking, tiered vehicle pricing (`HATCHBACK`, `SEDAN`, `SUV`), explicit ride lifecycle state validation, driver availability management, 1–5 star ratings, and revenue aggregation.
- **Problem Statement:** In `Oops.ipynb`, `Driver.accept_ride()` set `self.__available = False` in memory, had no mechanism to complete a trip or release the driver for subsequent bookings, used a flat `distance * 20` formula without vehicle tiers or base fare, and printed unmasked phone numbers.
- **Project Category:** Category A — Standalone & Transactional Web Application
- **Application Type:** FastAPI Operations Console (`web_app.py`) + Headless CLI (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0` + Part 2.1 Privacy Sanitization; 3/3 unit tests passing).

#### 8.3.2 Features
- **Core Features (Implemented in `src/ride_sharing.py`, `main.py`, and `web_app.py`):**
  - Phone number masking via `mask_phone(phone)` (replacing all leading characters except the last 4 digits with `*`, e.g., `"0000003210"` -> `"******3210"`).
  - Rider registration (`register_rider(name, phone)`) and driver registration (`register_driver(name, phone, car_model, vehicle_type, location)`).
  - Tiered fare estimation via `estimate_fare(distance_km, vehicle_type)` using `BASE_FARE = 30.0` plus per-kilometer rates: `HATCHBACK` (`Rs. 15.0/km`), `SEDAN` (`Rs. 20.0/km`), and `SUV` (`Rs. 28.0/km`).
  - Automatic driver dispatch (`request_ride()`): searches for the first available driver (`available = 1`) matching the requested `vehicle_type`, falls back to any available driver if the preferred tier is busy, marks the assigned driver unavailable (`available = 0`), and records the ride in `IN_PROGRESS` status using the assigned driver's actual `vehicle_type`.
  - Validated ride state transitions (`update_ride_status(ride_id, new_status)`) enforcing `VALID_TRANSITIONS`: when a ride transitions from `IN_PROGRESS` to `COMPLETED`, the driver's `available` flag is restored to `1` and their `location` is updated to the ride's `dropoff` location; when `CANCELLED`, `available` is restored to `1` without changing `location`.
  - Post-trip 1–5 star driver rating (`rate_ride(ride_id, rating)`) restricted strictly to `COMPLETED` rides.
  - SQL-aggregated fleet performance (`list_drivers()`) and platform analytics (`analytics()`).

#### 8.3.3 Technology Stack
| Library / Module | Purpose in Project 03 |
| :--- | :--- |
| `sqlite3` (stdlib) | Relational storage for `riders`, `drivers`, and `rides` tables, including `JOIN` and `LEFT JOIN ... GROUP BY` analytical queries. |
| `dataclasses` (stdlib) | `@dataclass(frozen=True)` `RideRecord` domain transfer object. |
| `fastapi`, `uvicorn`, `pydantic` | REST API routes (`/api/overview`, `/api/estimate`, `/api/rides`, `/api/rides/{ride_id}/complete`, `/api/rides/{ride_id}/rate/{rating}`), `BookRideRequest` validation, and single-page HTML console. |

#### 8.3.4 Directory Structure
```text
projects/03-ride-sharing-oop-system/
├── README.md                  # Project documentation & usage instructions
├── main.py                    # CLI entry point (--demo)
├── requirements.txt           # fastapi>=0.110.0, uvicorn>=0.29.0
├── screenshots/
│   └── dashboard.png          # Verified browser screenshot of Ride-Sharing Operations Console
├── src/
│   ├── __init__.py
│   └── ride_sharing.py        # RidePlatform, RideRecord, VEHICLE_RATES, VALID_TRANSITIONS, mask_phone, estimate_fare
├── tests/
│   └── test_ride_sharing.py   # 3 unit tests covering masking, fare tiers, lifecycle, rating, and invalid transitions
└── web_app.py                 # FastAPI web console
```

#### 8.3.5 Architecture
```mermaid
stateDiagram-v2
    [*] --> IN_PROGRESS : request_ride()<br/>(Assigns driver · Sets driver.available = 0)
    IN_PROGRESS --> COMPLETED : update_ride_status("COMPLETED")<br/>(Sets driver.available = 1 · Updates driver.location = dropoff)
    IN_PROGRESS --> CANCELLED : update_ride_status("CANCELLED")<br/>(Sets driver.available = 1 · Keeps driver.location)
    COMPLETED --> COMPLETED : rate_ride(1..5)<br/>(Allowed only in COMPLETED state)
    COMPLETED --> [*]
    CANCELLED --> [*]
```
*(Note on `VALID_TRANSITIONS`: Although `VALID_TRANSITIONS` in `src/ride_sharing.py` defines `"REQUESTED": {"IN_PROGRESS", "CANCELLED"}`, `request_ride()` immediately dispatches an available driver and inserts the row with `status = 'IN_PROGRESS'`.)*

#### 8.3.6 Execution Workflow
1. **Initialization & Seeding:** `RidePlatform(db_path)` connects to SQLite and creates `riders`, `drivers`, and `rides`. Calling `seed_demo_data()` registers 2 riders (`Aarav Shah`, `Meera Joshi` with synthetic phone numbers `0000000000` and `0000000001`), registers 3 drivers across Surat locations (`Rahul Verma` in `Adajan` with `HATCHBACK`, `Ronit Desai` in `Vesu` with `SEDAN`, `Vikram Nair` in `Piplod` with `SUV`), completes and rates 2 rides, and leaves 1 ride `IN_PROGRESS`.
2. **Dispatch (`request_ride`):** Validates non-empty pickup/dropoff and positive distance, computes `fare = estimate_fare(distance_km, vtype)`, queries `SELECT * FROM drivers WHERE available = 1 AND vehicle_type = ? ORDER BY driver_id LIMIT 1` (falling back to any available driver if none match `vtype`), raises `RuntimeError("No drivers are currently available.")` if all drivers are busy, and atomically marks the driver busy and inserts the ride.
3. **Completion & Rating:** `update_ride_status(ride_id, "COMPLETED")` verifies the transition is legal in `VALID_TRANSITIONS[row["status"]]`, updates `rides.status`, frees the driver at the new dropoff location, and enables `rate_ride(ride_id, rating)`.

#### 8.3.7 Python Concepts Demonstrated
- **State Machine Enforcement via Dictionary of Sets (`src/ride_sharing.py` lines 25–30):**
  - *Beginner explanation:* A completed or cancelled ride should never be completed a second time. Storing allowed next statuses in a dictionary makes it easy to check if a status change is legal.
  - *Technical explanation:* `VALID_TRANSITIONS` maps each state string to a `set` of valid target states (`"IN_PROGRESS": {"COMPLETED", "CANCELLED"}`, `"COMPLETED": set()`). `update_ride_status()` checks `if target not in VALID_TRANSITIONS[row["status"]]: raise ValueError(...)`, providing $O(1)$ transition validation.
- **OOP Inheritance Evolution (`learning-archive/original-notebooks/Oops.ipynb` Cells 14–26 vs. `src/ride_sharing.py`):**
  - In `Oops.ipynb`, `class User` encapsulates `self.__phone` (name-mangled private attribute), and `class Rider(User)` and `class Driver(User)` call `super().__init__(name, phone)`. In `src/ride_sharing.py`, those entities are persisted in normalized SQLite tables (`riders`, `drivers`, `rides`) managed by `RidePlatform` and represented in memory by the frozen `RideRecord` dataclass.

#### 8.3.8 Important Source-Code Walkthrough
- **projects/03-ride-sharing-oop-system/src/ride_sharing.py:**
  - `mask_phone(phone: str) -> str` (lines 33–37): Returns `"****"` for strings of length $\le 4$, and `"*" * (len(cleaned) - 4) + cleaned[-4:]` otherwise.
  - `estimate_fare(distance_km: float, vehicle_type: str = "SEDAN") -> float` (lines 40–46): Computes `round(BASE_FARE + distance_km * VEHICLE_RATES[vtype], 2)`. For `10 km` in a `SEDAN` (`20.0/km`), fare is `30.0 + 10 * 20.0 = 230.0`. For `10 km` in an `SUV` (`28.0/km`), fare is `30.0 + 10 * 28.0 = 310.0`.
  - `list_drivers(self)` (lines 222–236): Executes a `LEFT JOIN` between `drivers` and `rides` with conditional aggregation (`COUNT(CASE WHEN r.status = 'COMPLETED' THEN 1 END)`, `COALESCE(SUM(CASE WHEN r.status = 'COMPLETED' THEN r.fare ELSE 0 END), 0)`, and `ROUND(AVG(r.rating), 2)`).

#### 8.3.9 Database Documentation
```mermaid
erDiagram
    RIDERS ||--o{ RIDES : "books"
    DRIVERS ||--o{ RIDES : "fulfills"
    RIDERS {
        INTEGER rider_id PK "AUTOINCREMENT"
        TEXT name "NOT NULL"
        TEXT phone_masked "NOT NULL (e.g. ******0000)"
    }
    DRIVERS {
        INTEGER driver_id PK "AUTOINCREMENT"
        TEXT name "NOT NULL"
        TEXT phone_masked "NOT NULL"
        TEXT car_model "NOT NULL"
        TEXT vehicle_type "HATCHBACK | SEDAN | SUV"
        TEXT location "Current neighborhood"
        INTEGER available "1 (free) or 0 (on trip)"
    }
    RIDES {
        INTEGER ride_id PK "AUTOINCREMENT"
        INTEGER rider_id FK "Logical FK to riders.rider_id"
        INTEGER driver_id FK "Logical FK to drivers.driver_id"
        TEXT vehicle_type "Assigned vehicle tier"
        TEXT pickup "NOT NULL"
        TEXT dropoff "NOT NULL"
        REAL distance_km "NOT NULL"
        REAL fare "NOT NULL"
        TEXT status "IN_PROGRESS | COMPLETED | CANCELLED"
        INTEGER rating "NULL or 1..5"
        TEXT created_at "YYYY-MM-DD HH:MM:SS"
    }
```

#### 8.3.10 API Documentation
Defined in :

| Method | Endpoint Path | Parameters | Success Response (`200 OK`) | Error Responses |
| :---: | :--- | :--- | :--- | :--- |
| `GET` | `/` | None | `HTMLResponse` (Operations Console UI) | — |
| `GET` | `/api/overview` | None | JSON: `{"analytics": {...}, "drivers": [...], "rides": [...]}` | — |
| `GET` | `/api/estimate` | Query: `distance_km: float`, `vehicle_type: str = "SEDAN"` | JSON: `{"estimated_fare": 230.0}` | `400 Bad Request` (`ValueError`) |
| `POST` | `/api/rides` | Body (`BookRideRequest`): `rider_name`, `phone="0000000000"`, `pickup`, `dropoff`, `distance_km`, `vehicle_type="SEDAN"` | JSON: Serialized `RideRecord` dictionary | `400 Bad Request` (`ValueError`, `RuntimeError`) |
| `POST` | `/api/rides/{ride_id}/complete` | Path: `ride_id: int` | JSON: Updated `RideRecord` with `status="COMPLETED"` | `400 Bad Request` (`KeyError`, `ValueError`) |
| `POST` | `/api/rides/{ride_id}/rate/{rating}` | Path: `ride_id: int`, `rating: int` | JSON: Updated `RideRecord` with `rating` | `400 Bad Request` (`KeyError`, `ValueError`) |

#### 8.3.11 Installation and Execution
```bash
# Headless CLI Demo
(cd projects/03-ride-sharing-oop-system && python main.py --demo)

# FastAPI Operations Console on http://127.0.0.1:8000
(cd projects/03-ride-sharing-oop-system && uvicorn web_app:app --reload)
```

#### 8.3.12 Testing
- **Test File:**  (`TestRidePlatform(unittest.TestCase)`)
- **Verified Test Cases (3/3 Passing in 0.002s on 2026-11-29):**
  1. `test_phone_masking_and_fare_tiers`: Verifies `mask_phone("0000003210") == "******3210"`, `estimate_fare(10, "SEDAN") == 230.0`, and `estimate_fare(10, "SUV") == 310.0`.
  2. `test_ride_lifecycle_and_rating`: Dispatches the only driver, verifies a second `request_ride()` raises `RuntimeError` while the driver is busy, verifies rating an `IN_PROGRESS` ride raises `ValueError`, completes the ride, rates it `5`, and checks `analytics()["total_revenue"] == 230.0`.
  3. `test_invalid_transition_rejected`: Cancels an active ride and verifies attempting to transition `CANCELLED -> COMPLETED` raises `ValueError`.

#### 8.3.13 Security
- **Implemented Controls:** Automatic phone-number masking before database insertion (`phone_masked` column stores only masked strings like `******0000`, never full raw phone numbers); synthetic `000000000x` demo phone numbers; parameterized SQL queries (`?`).
- **Limitations:** No authentication guard on `web_app.py` routes (appropriate for a local dispatch simulator without sensitive personal data).

#### 8.3.14 Limitations and Future Improvements
- **Current Limitations:** If a requested vehicle tier is unavailable and `request_ride()` falls back to a driver of a different tier, `fare` is calculated using the requested tier (`vtype`) while `rides.vehicle_type` stores `driver["vehicle_type"]`. Also, `api_book_ride` in `web_app.py` calls `register_rider()` on every booking rather than reusing an existing `rider_id`.
- **Proposed Future Enhancements:** Recalculate `fare = estimate_fare(distance_km, driver["vehicle_type"])` when fallback dispatch occurs, and expose a `/api/rides/{ride_id}/cancel` endpoint in `web_app.py`.

#### 8.3.15 Learning Outcomes
- Modeling finite state machines (`IN_PROGRESS -> COMPLETED / CANCELLED`) with resource locking/unlocking (`available = 0 / 1`).
- Writing SQL conditional aggregations (`CASE WHEN ... END`, `COALESCE`, `LEFT JOIN`) for per-entity KPIs.

#### 8.3.16 Interview Preparation (Project 03)
1. **Q (Beginner): How does `mask_phone()` protect rider and driver privacy in Project 03?**
   - **A:** Before any rider or driver record is inserted into SQLite, `register_rider()` and `register_driver()` pass the phone string through `mask_phone()`, which replaces all characters except the final 4 digits with asterisks (`*`). Thus, the database column `phone_masked` never stores the raw phone number.
2. **Q (Intermediate): Walk through what happens in `RidePlatform` when a ride is completed.**
   - **A:** `update_ride_status(ride_id, "COMPLETED")` fetches the ride row, verifies `"COMPLETED" in VALID_TRANSITIONS[row["status"]]`, and inside a `with self._conn:` transaction updates `rides.status = 'COMPLETED'` and executes `UPDATE drivers SET available = 1, location = ? WHERE driver_id = ?` using `row["dropoff"]`. This atomically frees the driver for future rides at their new destination.

### 8.4 Project 04 — Akshay Restaurant POS & Billing



#### 8.4.1 Project Identity
- **Project Number:** `04`
- **Official Project Name:** Akshay Restaurant — POS & Billing System
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 63–64: "Akshay Restaurant").
- **Purpose:** Provide a Point-of-Sale (POS) billing, inventory stock management, receipt formatting, and sales analytics application with exact `Decimal` tax/discount calculations and safe environment-configured demo UPI payment URI generation.
- **Problem Statement:** In `basic.ipynb` (Cells 63–64), the billing script used binary floating-point numbers (`round(grand_total * 0.18, 2)`), had no persistent order history or inventory stock tracking, and loaded a local `qr.jpeg` image that encoded a personal UPI Virtual Payment Address (VPA).
- **Project Category:** Category A — POS Web Application + CLI
- **Application Type:** FastAPI POS Web Dashboard (`web_app.py`) + Headless CLI (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0`; 4/4 unit tests passing).

#### 8.4.2 Features
- **Core Features (Implemented in `src/billing.py`, `main.py`, and `web_app.py`):**
  - 20-item pre-seeded restaurant menu (`INITIAL_MENU`) across 5 categories (`Snacks`, `Mains`, `Starters`, `South Indian`, `Desserts`, `Beverages`) with live stock counts in SQLite (`menu_items`).
  - Case-insensitive menu lookup and stock validation (`Insufficient stock for '...'`).
  - `Decimal` bill calculation (`calculate_bill(cart, coupon_code)`) computing `subtotal`, **18% GST** (`GST_RATE = Decimal("0.18")`), gross total (`subtotal + gst`), percentage coupon discount applied to gross total (`WELCOME10` = `10%`, `SAVE15` = `15%`), and `final_amount`.
  - Atomic order placement (`place_order()`) that deducts ordered quantities from `menu_items.stock` and persists the order (with JSON-serialized line items) in `orders`.
  - Safe, RFC-encoded demo UPI payment URI builder (`build_upi_uri(amount)`) reading `UPI_VPA` (default `"demo-restaurant@upi"`) and `MERCHANT_NAME` (default `"AkshayRestaurant"`) from environment variables:
    `upi://pay?pa=demo-restaurant%40upi&pn=AkshayRestaurant&am=<amount>&cu=INR`.
  - Payment card number validation and masking (`mask_card_number(card_number)` requiring 12–19 digits and returning `"**** **** **** <last4>"`).
  - Formatted 44-column receipt generator (`format_receipt(order)`) saved to `outputs/demo_receipt.txt` in demo mode.
  - Sales analytics (`sales_analytics()`) calculating `total_orders`, `total_revenue`, `total_gst_collected`, `avg_order_value`, and the top 5 best-selling menu items.
- **Optional Functionality:**
  - `qrcode>=7.4` and `Pillow>=10.0` are listed as optional packages in `requirements.txt` for users who wish to render the generated `upi_uri` string into a PNG image (as in `basic.ipynb` Cell 64).

#### 8.4.3 Technology Stack
| Library / Module | Purpose in Project 04 |
| :--- | :--- |
| `decimal` (stdlib) | Exact currency arithmetic (`_money()`, `TWO_PLACES = Decimal("0.01")`, `ROUND_HALF_UP`). |
| `sqlite3` & `json` (stdlib) | Persistent storage of `menu_items` and `orders` (with line items stored in `items_json`). |
| `urllib.parse.quote` & `os` (stdlib) | URL-encoding `UPI_VPA` and `MERCHANT_NAME` environment variables into `upi://pay` URIs. |
| `fastapi`, `uvicorn`, `pydantic` | POS web application (`GET /`, `GET /api/overview`, `POST /api/orders`) and `PlaceOrderRequest` schema. |

#### 8.4.4 Directory Structure
```text
projects/04-restaurant-billing-and-qr-payment/
├── .env.example               # UPI_VPA=demo-restaurant@upi, MERCHANT_NAME=AkshayRestaurant
├── README.md                  # Project overview & setup instructions
├── main.py                    # CLI entry point (--demo) writing outputs/demo_receipt.txt
├── outputs/
│   └── demo_receipt.txt       # Formatted receipt generated by main.py --demo
├── requirements.txt           # fastapi, uvicorn + optional qrcode, Pillow
├── screenshots/
│   └── dashboard.png          # Verified browser screenshot of Akshay Restaurant POS UI
├── src/
│   ├── __init__.py
│   └── billing.py             # RestaurantPOS, BillBreakdown, INITIAL_MENU, build_upi_uri, mask_card_number
├── tests/
│   └── test_billing.py        # 4 unit tests
└── web_app.py                 # FastAPI POS interface
```

#### 8.4.5 Architecture
```mermaid
flowchart LR
    subgraph Inputs["Order & Config Inputs"]
        CART["Cart Dict {item_name: qty}<br/>+ Coupon (WELCOME10 / SAVE15)<br/>+ Payment Method"]
        ENV[".env.example / Environment<br/>UPI_VPA=demo-restaurant@upi<br/>MERCHANT_NAME=AkshayRestaurant"]
    end

    subgraph POS["RestaurantPOS (src/billing.py)"]
        CALC["calculate_bill()<br/>Subtotal -> +18% GST -> -Coupon%<br/>(Decimal ROUND_HALF_UP)"]
        PLACE["place_order()<br/>Deduct stock · Build UPI URI · Save Order"]
        URI["build_upi_uri()<br/>upi://pay?pa=...&pn=...&am=...&cu=INR"]
        REC["format_receipt() & sales_analytics()"]
    end

    subgraph Storage["SQLite & File Outputs"]
        DB[("restaurant.db / :memory:<br/>Tables: menu_items, orders")]
        TXT["outputs/demo_receipt.txt"]
    end

    CART --> CALC --> PLACE
    ENV --> URI --> PLACE
    PLACE <--> DB
    DB --> REC --> TXT
```

#### 8.4.6 Execution Workflow
1. **Menu Seeding:** On initialization, `RestaurantPOS._init_schema()` creates `menu_items` and `orders`. If `menu_items` has 0 rows, `self._conn.executemany(...)` seeds all 20 items from `INITIAL_MENU`.
2. **Bill Calculation (`calculate_bill`):** Validates that `cart` is non-empty and every item quantity is $> 0$, queries `SELECT price, stock FROM menu_items WHERE LOWER(name) = LOWER(?)`, raises `KeyError` if an item is unknown or `ValueError` if `qty > row["stock"]`, and accumulates `subtotal`. Next, it computes:
   - $\text{gst} = \text{quantize}(\text{subtotal} \times 0.18)$
   - $\text{gross} = \text{subtotal} + \text{gst}$
   - $\text{discount} = \text{quantize}(\text{gross} \times \text{COUPONS}[\text{code}])$ (if a coupon is supplied; raises `ValueError` on invalid coupon codes)
   - $\text{final\_amount} = \text{gross} - \text{discount}$
3. **Order Placement (`place_order`):** Validates `payment_method.strip().lower() in VALID_PAYMENT_METHODS` (`"credit card"`, `"debit card"`, `"upi"`, `"qr code"`, `"cash"`), calls `calculate_bill()`, generates `upi_uri = build_upi_uri(bill.final_amount)` when method is `"upi"` or `"qr code"`, decrements `menu_items.stock` for each ordered item, and inserts the order row into `orders`.

#### 8.4.7 Python Concepts Demonstrated
- **Decimal Quantization Pipeline (`src/billing.py` lines 53–54, 134–166):**
  - Wrapping every intermediate multiplication (`subtotal * GST_RATE`, `gross * COUPONS[code]`) in `_money()` ensures that tax and discount line items on the printed receipt always sum to the exact `final_amount` down to the paisa (`0.01`).
- **JSON Serialization of Line Items Inside Relational Rows (`src/billing.py` lines 187–225):**
  - `place_order()` serializes `normalized_items` (`[{"name": ..., "qty": ..., "unit_price": ..., "line_total": ...}]`) via `json.dumps()` into `orders.items_json`, and `get_order()` deserializes `d["items"] = json.loads(d.pop("items_json"))`.

#### 8.4.8 Important Source-Code Walkthrough
- **projects/04-restaurant-billing-and-qr-payment/src/billing.py:**
  - `mask_card_number(card_number: str) -> str` (lines 57–61): Strips non-digit characters (`"".join(ch for ch in card_number if ch.isdigit())`), enforces $12 \le \text{len(digits)} \le 19$, and returns `f"**** **** **** {digits[-4:]}"`.
  - `build_upi_uri(amount: Decimal) -> str` (lines 64–67): Uses `urllib.parse.quote` to escape `@` and spaces in `UPI_VPA` and `MERCHANT_NAME`.
  - `sales_analytics(self)` (lines 231–246): Aggregates total revenue, total GST, average order value, and top 5 selling items across up to 1,000 orders using `Decimal` generator sums.

#### 8.4.9 Database Documentation
- **Tables in `restaurant.db` (`src/billing.py` lines 88–112):**
  - `menu_items`: `item_id INTEGER PRIMARY KEY AUTOINCREMENT`, `name TEXT UNIQUE NOT NULL`, `category TEXT NOT NULL`, `price TEXT NOT NULL`, `stock INTEGER NOT NULL DEFAULT 25`.
  - `orders`: `order_id INTEGER PRIMARY KEY AUTOINCREMENT`, `customer_name TEXT NOT NULL`, `items_json TEXT NOT NULL`, `subtotal TEXT NOT NULL`, `gst TEXT NOT NULL`, `discount TEXT NOT NULL`, `final_amount TEXT NOT NULL`, `coupon_code TEXT NOT NULL DEFAULT ''`, `payment_method TEXT NOT NULL`, `upi_uri TEXT NOT NULL DEFAULT ''`, `created_at TEXT NOT NULL`.

#### 8.4.10 API Documentation
Defined in :

| Method | Endpoint Path | Parameters | Success Response (`200 OK`) | Error Responses |
| :---: | :--- | :--- | :--- | :--- |
| `GET` | `/` | None | `HTMLResponse` (POS & Billing Web UI) | — |
| `GET` | `/api/overview` | Query: `category: str = ""` | JSON: `{"menu": [...], "orders": [...], "analytics": {...}}` | — |
| `POST` | `/api/orders` | Body (`PlaceOrderRequest`): `customer_name="Walk-in Guest"`, `cart: Dict[str, int]`, `payment_method="qr code"`, `coupon_code=""` | JSON: `{"order": {...}, "receipt": "..."}` | `400 Bad Request` (`ValueError`, `KeyError`) |

#### 8.4.11 Installation and Execution
```bash
# Headless CLI Demo (seeds 3 orders, prints receipt, saves outputs/demo_receipt.txt)
(cd projects/04-restaurant-billing-and-qr-payment && python main.py --demo)

# Launch FastAPI POS Web App on http://127.0.0.1:8000
(cd projects/04-restaurant-billing-and-qr-payment && uvicorn web_app:app --reload)
```

#### 8.4.12 Testing
- **Test File:**  (`TestRestaurantPOS(unittest.TestCase)`)
- **Verified Test Cases (4/4 Passing in 0.002s on 2026-11-29):**
  1. `test_decimal_billing_and_coupons`: Verifies `{"Pizza": 2, "Tea": 2}` with `WELCOME10` produces `subtotal = 530.00`, `gst = 95.40`, `discount = 62.54` (10% of `625.40`), and `final_amount = 562.86`.
  2. `test_order_deducts_stock_and_updates_analytics`: Places a QR order for `{"Biryani": 2}` (`519.20`), verifies `"upi://pay?" in order["upi_uri"]`, and verifies `total_orders == 1`.
  3. `test_invalid_coupon_and_excess_stock_rejected`: Asserts `ValueError` on coupon `"FAKE99"` and on ordering `500` units of `"Chocolate Cake"` (stock is `15`).
  4. `test_card_masking_and_demo_upi`: Verifies `mask_card_number("4111-1111-1111-4242") == "**** **** **** 4242"` and `"demo-restaurant%40upi"` in `build_upi_uri(Decimal("100.00"))`.

#### 8.4.13 Security
- **Implemented Controls:** Personal `qr.jpeg` removed from the repository and blocked in `.gitignore` and `scripts/security_scan.py`; `build_upi_uri()` defaults to `demo-restaurant@upi` and is guarded by the security scanner regex `upi://pay\?pa=(?!demo[-_a-z0-9]*@upi)...`; card numbers are masked via `mask_card_number()`; SQL queries are parameterized (`?`).
- **Explicit Payment Disclaimer:** Generating a `upi://pay` URI is a local string-formatting demonstration only; the application does not integrate with any banking gateway or process live payments.

#### 8.4.14 Limitations and Future Improvements
- **Current Limitations:** Discounts are calculated on the gross amount (`subtotal + gst`) rather than pre-tax subtotal (matching the original notebook's formula `final_amount = round((grand_total + gst) * 0.90, 2)`); no endpoint exists to restock depleted `menu_items`.
- **Proposed Future Enhancements:** Add a pre-tax vs. post-tax discount toggle and an inventory restock endpoint (`POST /api/menu/{item_id}/restock`).

#### 8.4.15 Learning Outcomes
- Replacing hardcoded personal payment assets (`qr.jpeg`) with environment-variable configuration (`.env.example`) and RFC-compliant URI builders.
- Combining inventory stock checks and order persistence inside atomic SQLite transactions.

#### 8.4.16 Interview Preparation (Project 04)
1. **Q (Beginner): In Project 04, why is the coupon discount applied after adding 18% GST?**
   - **A:** That preserves the exact business formula from the original notebook (`basic.ipynb` Cell 64), where `gst = round(grand_total * 0.18, 2)`, `final_amount = round(grand_total + gst, 2)`, and `final_amount = round(final_amount * 0.90, 2)`. In `src/billing.py`, `calculate_bill()` computes `gross = _money(subtotal + gst)` and `discount = _money(gross * COUPONS[code])`.
2. **Q (Security): How did the repository remediate the privacy risk discovered in the original restaurant billing notebook?**
   - **A:** The original notebook opened a local `qr.jpeg` file that decoded to a personal UPI Virtual Payment Address. The image was removed from the public package, added to `.gitignore`, and replaced with `build_upi_uri()` reading `UPI_VPA` from environment variables (defaulting to `demo-restaurant@upi`), while `scripts/security_scan.py` enforces a regex rule that fails CI if any non-demo `upi://pay?pa=` identifier or `qr.jpeg` file appears anywhere in the repository.

### 8.5 Project 05 — Even-Odd & Number Arcade



#### 8.5.1 Project Identity
- **Project Number:** `05`
- **Official Project Name:** Even-Odd & Number Arcade (Virtual Coins)
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 13–16: CLI number/even-odd loops and dark-mode Tkinter GUIs).
- **Purpose:** Provide a virtual-coin arcade game engine supporting 3 game modes, 3 starting-balance difficulty tiers, persistent SQLite player profiles, win-streak tracking, unlockable achievement badges, a leaderboard, and deterministic RNG seeding.
- **Problem Statement:** In `Untitled5.ipynb`, game logic was duplicated across 4 cells, relied on global mutable `balance = 1000` state, lacked negative-bet validation in early cells, could not be unit-tested deterministically due to unseeded global `random.randrange()`, and lost all state on exit.
- **Project Category:** Category A — Browser Game + CLI + Desktop GUI
- **Application Type:** FastAPI Browser Arcade (`web_app.py`) + Headless CLI (`main.py`) + Legacy Tkinter GUI (`src/gui.py`)
- **Current Implementation Status:** Completed (`v2.0.0`; 3/3 unit tests passing. See Section 4.4 `D-03` regarding legacy `src/gui.py` class-name drift).

#### 8.5.2 Features
- **Core Features (Implemented in `src/engine.py`, `main.py`, and `web_app.py`):**
  - Three difficulty tiers defining initial virtual coin balances (`DIFFICULTY_START_BALANCE`): `"easy"` (`2,000` coins), `"standard"` (`1,000` coins), and `"high_stakes"` (`500` coins).
  - Three game modes in `play_round(username, mode, choice, bet)`:
    1. `"even_odd"`: System rolls `0..999` (`self._rng.randrange(0, 1000)`); player chooses `"even"` or `"odd"`; win pays `+2 * bet` (`net = bet * 2`), loss deducts `-bet`.
    2. `"high_low"`: System rolls `0..99` (`self._rng.randrange(0, 100)`); player chooses `"high"` (`50..99`) or `"low"` (`0..49`); win pays `+2 * bet`, loss deducts `-bet`.
    3. `"number_0_9"`: System rolls `0..9` (`self._rng.randrange(0, 10)`); player guesses an integer `0..9`; exact match pays `+10 * bet` (`net = bet * 10`), loss deducts `-bet`.
  - Automatic achievement badge evaluation on every round: `"First Win"` (`wins >= 1`), `"Hot Streak x3"` (`streak >= 3`), `"High Roller"` (`bet >= 250 and won`), and `"Bullseye 10x"` (`mode == "number_0_9" and won`).
  - Persistent SQLite player profiles (`players`) and round history (`rounds`), plus profile reset (`reset_player(username, difficulty)`) and top-balance leaderboard (`leaderboard(limit=10)`).
  - Instance-isolated `self._rng = random.Random(seed)` for deterministic testing.

#### 8.5.3 Technology Stack
| Library / Module | Purpose in Project 05 |
| :--- | :--- |
| `random` (stdlib) | `random.Random(seed)` isolated pseudorandom number generator. |
| `sqlite3` & `json` (stdlib) | Persistence for `players` (with `achievements_json`) and `rounds`. |
| `dataclasses` (stdlib) | `@dataclass(frozen=True)` `RoundResult` return object. |
| `fastapi`, `uvicorn`, `pydantic` | Browser arcade API (`/api/state`, `/api/play`, `/api/reset/{username}`) and single-page UI. |
| `tkinter` (stdlib) | Used in `src/gui.py` for the legacy desktop window. |

#### 8.5.4 Directory Structure
```text
projects/05-even-odd-number-betting-game/
├── README.md                  # Project overview & run instructions
├── main.py                    # CLI entry point (--demo, --gui)
├── requirements.txt           # fastapi>=0.110.0, uvicorn>=0.29.0
├── screenshots/
│   └── dashboard.png          # Verified browser screenshot of Even-Odd & Number Arcade
├── src/
│   ├── __init__.py
│   ├── engine.py              # GameService, RoundResult, DIFFICULTY_START_BALANCE
│   └── gui.py                 # Legacy Tkinter desktop GUI (imports v1 BettingGameEngine)
├── tests/
│   └── test_engine.py         # 3 unit tests
└── web_app.py                 # FastAPI browser arcade application
```

#### 8.5.5 Architecture
```mermaid
flowchart LR
    subgraph Interfaces["User Interfaces"]
        WEB["FastAPI Browser Arcade (web_app.py)<br/>GET /, GET /api/state, POST /api/play, POST /api/reset/{user}"]
        CLI["CLI Demo (main.py --demo)"]
        GUI["Legacy Tkinter GUI (src/gui.py)<br/>(Note: references v1 BettingGameEngine)"]
    end

    subgraph Engine["GameService (src/engine.py)"]
        RNG["self._rng = random.Random(seed)"]
        MODES["play_round()<br/>even_odd (0..999, +2x)<br/>high_low (0..99, +2x)<br/>number_0_9 (0..9, +10x)"]
        ACH["Achievement Evaluator<br/>First Win · Hot Streak x3 · High Roller · Bullseye 10x"]
    end

    subgraph DB["SQLite (game.db / :memory:)"]
        TBL[("Tables: players, rounds")]
    end

    WEB --> Engine
    CLI --> Engine
    Engine --> RNG
    Engine --> MODES --> ACH
    Engine <--> TBL
```

#### 8.5.6 Execution Workflow
1. **Profile Resolution (`ensure_player`):** Checks if `username` exists in `players`; if not, inserts a new row with `balance = DIFFICULTY_START_BALANCE[diff]` (`1000` for `"standard"`). Parses `achievements_json` into a Python `list`.
2. **Wager & Mode Validation (`play_round`):** Verifies `balance > 0` (raises `RuntimeError` if bankrupt), `bet > 0`, and `bet <= balance` (raises `ValueError` otherwise). Evaluates the selected mode against `self._rng.randrange(...)`, computes `net`, updates `wins`, `losses`, `streak`, `best_streak`, checks the 4 achievement conditions, and commits both `UPDATE players` and `INSERT INTO rounds` atomically.

#### 8.5.7 Python Concepts Demonstrated
- **Deterministic Seeding with `random.Random(seed)` (`src/engine.py` line 40):**
  - *Beginner explanation:* Testing a game that uses random numbers is hard if the numbers change every time. Creating a private `random.Random(42)` object inside the game class makes the sequence of rolls 100% repeatable during tests.
  - *Technical explanation:* Unlike `random.seed(42)`, which mutates process-wide global RNG state across all modules, `self._rng = random.Random(seed)` encapsulates RNG state per `GameService` instance.

#### 8.5.8 Important Source-Code Walkthrough
- **projects/05-even-odd-number-betting-game/src/engine.py:**
  - `GameService.play_round(self, username: str, mode: str, choice: str, bet: int) -> RoundResult` (lines 103–178): Implements all three game modes, payout multipliers, streak tracking, achievement unlocking, and database persistence.
- **projects/05-even-odd-number-betting-game/src/engine.py** (Verified Discrepancy `D-03`):
  - Line 9 contains `from src.engine import BettingGameEngine` (the v1 class name before v2.0.0 renamed the engine to `GameService`). Because `main.py` only imports `src.gui` inside `if args.gui:`, `python main.py --demo`, `uvicorn web_app:app`, and `test_engine.py` all run without error, whereas `python main.py --gui` raises `ImportError` unless `src/gui.py` is updated to instantiate `GameService`.

#### 8.5.9 Database Documentation
- **Tables in `game.db` (`src/engine.py` lines 44–71):**
  - `players`: `username TEXT PRIMARY KEY`, `difficulty TEXT NOT NULL DEFAULT 'standard'`, `balance INTEGER NOT NULL`, `wins INTEGER NOT NULL DEFAULT 0`, `losses INTEGER NOT NULL DEFAULT 0`, `streak INTEGER NOT NULL DEFAULT 0`, `best_streak INTEGER NOT NULL DEFAULT 0`, `achievements_json TEXT NOT NULL DEFAULT '[]'`.
  - `rounds`: `round_id INTEGER PRIMARY KEY AUTOINCREMENT`, `username TEXT NOT NULL`, `mode TEXT NOT NULL`, `choice TEXT NOT NULL`, `bet INTEGER NOT NULL`, `system_number INTEGER NOT NULL`, `won INTEGER NOT NULL`, `net_change INTEGER NOT NULL`, `balance_after INTEGER NOT NULL`, `created_at TEXT NOT NULL`.

#### 8.5.10 API Documentation
Defined in :

| Method | Endpoint Path | Parameters | Success Response (`200 OK`) | Error Responses |
| :---: | :--- | :--- | :--- | :--- |
| `GET` | `/` | None | `HTMLResponse` (Browser Arcade UI) | — |
| `GET` | `/api/state` | Query: `username: str = "Akshay"` | JSON: `{"player": {...}, "leaderboard": [...], "rounds": [...]}` | — |
| `POST` | `/api/play` | Body (`PlayRequest`): `username="Akshay"`, `mode="even_odd"`, `choice="even"`, `bet=100` | JSON: Serialized `RoundResult` dictionary | `400 Bad Request` (`ValueError`, `RuntimeError`) |
| `POST` | `/api/reset/{username}` | Path: `username: str` | JSON: Reset player profile dictionary | — |

#### 8.5.11 Installation and Execution
```bash
# Headless CLI Demo (seeds players Akshay & Riya with seed=42 and prints leaderboard)
(cd projects/05-even-odd-number-betting-game && python main.py --demo)

# Launch FastAPI Browser Arcade on http://127.0.0.1:8000
(cd projects/05-even-odd-number-betting-game && uvicorn web_app:app --reload)
```

#### 8.5.12 Testing
- **Test File:**  (`TestGameService(unittest.TestCase)`)
- **Verified Test Cases (3/3 Passing in 0.002s on 2026-11-29):**
  1. `test_all_three_modes_and_leaderboard`: Plays 1 round each of `even_odd`, `high_low`, and `number_0_9` for `"Alice"`, verifying `len(recent_rounds()) == 3` and leaderboard ordering.
  2. `test_validation_rejects_bad_bets_and_choices`: Asserts `ValueError` on invalid choice `"prime"`, out-of-range guess `"12"`, and over-balance wager `5000`.
  3. `test_reset_restores_balance`: Plays a round for `"Cara"`, calls `reset_player("Cara", "easy")`, and asserts `balance == 2000`.

#### 8.5.13 Security
- **Implemented Controls:** Strict wager bounds validation (`bet > 0` and `bet <= balance`), parameterized SQL (`?`), and virtual-coin-only operation.
- **Limitations:** `web_app.py` initializes `GameService(..., seed=42)` with a fixed seed (`42`), meaning the sequence of random rolls after server startup is deterministic unless `seed=None` is used.

#### 8.5.14 Limitations and Future Improvements
- **Current Limitations:** `src/gui.py` still imports the v1 `BettingGameEngine` class name (`D-03`); `number_0_9` calls `int(c)` before checking if `c` is numeric (raising a standard `ValueError` if non-numeric text is submitted); `web_app.py` uses `seed=42` rather than `seed=None`.
- **Proposed Future Enhancements:** Update `src/gui.py` to call `GameService.play_round()`, add a "Reset Profile" button in the browser UI (`web_app.py`), and use `seed=None` in `web_app.py` while keeping `seed=42` in tests and `--demo`.

#### 8.5.15 Learning Outcomes
- Decoupling stateful game rules and RNG seeding from web, CLI, and GUI presentation layers.

#### 8.5.16 Interview Preparation (Project 05)
1. **Q (Beginner): Why did the original notebook's Tkinter callback require `global balance`, and how does `GameService` eliminate it?**
   - **A:** In `Untitled5.ipynb` (Cells 15–16), `balance = 1000` was a module-level variable mutated directly inside `def play(choice):`. In `src/engine.py`, `GameService` encapsulates player state in the SQLite `players` table keyed by `username`, allowing multiple independent players to play concurrently without global variables.
2. **Q (Testing): How do you write deterministic unit tests for an application driven by random number generation?**
   - **A:** Inject an optional `seed: Optional[int] = None` into the service constructor and instantiate an instance-level generator `self._rng = random.Random(seed)`. In unit tests (`setUp`), pass `seed=42` so `self._rng.randrange(...)` produces an identical, reproducible sequence on every test run.

### 8.6 Project 06 — Student Information Portal



#### 8.6.1 Project Identity
- **Project Number:** `06`
- **Official Project Name:** Student Information Management Portal
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 1–17: MySQL `a01.the` student CRUD and Tkinter data-entry form).
- **Purpose:** Provide a dual-backend (SQLite default + optional MySQL) academic management system supporting student CRUD, course catalogs, attendance tracking, gradebook scoring, performance aggregation, CSV import/export, ReportLab PDF report generation, SQLite file backups, and `X-API-Key`-protected FastAPI routes.
- **Problem Statement:** `sql.ipynb` contained a hardcoded MySQL `root` password in source cells, lacked connection cleanup, supported only a live local MySQL server (`a01.the`), and had a bug in Cell 13 where `e1.delete(0, tk.END)` executed once at window startup instead of clearing form inputs after clicking "Save Data".
- **Project Category:** Category A — Multi-Backend Database Web Application
- **Application Type:** FastAPI Academic Portal (`web_app.py`) + Headless CLI (`main.py`) + Refactored Tkinter Form (`src/gui.py`)
- **Current Implementation Status:** Completed (`v2.0.0` + Part 2.1 API Auth Guard; 3/3 unit tests passing on SQLite).

#### 8.6.2 Features
- **Core Features (Implemented in `src/database.py`, `src/gui.py`, `main.py`, and `web_app.py`):**
  - Dual relational database abstraction (`StudentDatabase(backend="sqlite" | "mysql", sqlite_path=...)`) switching SQL placeholders (`?` for SQLite vs. `%s` for MySQL) and DDL syntax (`INTEGER PRIMARY KEY AUTOINCREMENT` vs. `INT AUTO_INCREMENT PRIMARY KEY`, `INSERT OR IGNORE` vs. `INSERT IGNORE`).
  - Domain validation (`validate_student(student)`) enforcing `student_id > 0`, non-empty `name`, `city`, `phone`, and `"@" in student.email`, plus duplicate `id` / `email` protection.
  - Full student CRUD: `insert_student()`, `list_students(query)` (case-insensitive search across `name`, `city`, and `email`), `update_email()`, and `delete_student()`.
  - Course registration (`add_course(code, title)`), attendance logging (`record_attendance(student_id, course_code, status, date_str)` validating `status in ("PRESENT", "ABSENT", "LATE")`), and grade recording (`record_grade(student_id, course_code, score)` validating $0 \le \text{score} \le 100$).
  - Per-student performance calculation (`student_performance(student_id)`) computing `avg_score` and `attendance_pct` (where both `PRESENT` and `LATE` count as attended: $100 \times \frac{\text{PRESENT} + \text{LATE}}{\text{total}}$).
  - CSV export (`export_csv()`) and import (`import_csv(csv_text)`) using `io.StringIO` and `csv.DictWriter` / `csv.DictReader`.
  - Programmatic PDF report generation (`generate_pdf_report(output_path)`) using **ReportLab** (`reportlab.pdfgen.canvas.Canvas` on `letter` page size with automatic page breaks when `y < 60`).
  - SQLite database file backup (`backup_sqlite(backup_path)`) via `shutil.copy2()`.
  - Refactored Tkinter desktop form (`src/gui.py`) that clears all 5 entry fields (`for ent in entries.values(): ent.delete(0, tk.END)`) after a successful save and closes the DB connection on `WM_DELETE_WINDOW`.
- **Optional Functionality:**
  - Optional MySQL backend (`backend="mysql"`), configured via `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME` environment variables (documented in `.env.example`) and `mysql-connector-python>=8.3.0`.
  - Configurable `STUDENT_DB_PATH` and `STUDENT_PORTAL_API_KEY` environment variables in `web_app.py`.

#### 8.6.3 Technology Stack
| Library / Module | Purpose in Project 06 |
| :--- | :--- |
| `sqlite3` (stdlib) | Default zero-configuration relational database engine. |
| `mysql-connector-python` (optional) | Lazy-imported inside `_connect()` only when `backend="mysql"`. |
| `reportlab` (`>=4.0.0`) | Generates `outputs/student_report.pdf` (`canvas.Canvas`, `Helvetica-Bold` / `Helvetica` fonts). |
| `csv`, `io`, `shutil` (stdlib) | In-memory CSV serialization/parsing and SQLite file backup. |
| `fastapi`, `uvicorn`, `pydantic` | Web portal, `FileResponse` / `PlainTextResponse` exports, and `Depends(require_api_key)` authentication guard. |
| `tkinter` (stdlib) | Desktop data-entry form in `src/gui.py`. |

#### 8.6.4 Directory Structure
```text
projects/06-student-database-manager/
├── .env.example               # Template for DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME
├── README.md                  # Project overview & setup instructions
├── main.py                    # CLI entry point (--demo, --gui)
├── outputs/
│   └── student_report.pdf     # Generated ReportLab PDF student performance report
├── requirements.txt           # fastapi, uvicorn, reportlab + optional mysql-connector-python
├── screenshots/
│   └── dashboard.png          # Verified browser screenshot of Student Information Portal
├── src/
│   ├── __init__.py
│   ├── database.py            # StudentDatabase, Student, validate_student
│   └── gui.py                 # Refactored Tkinter Student Data Entry form
├── tests/
│   └── test_database.py       # 3 unit tests (CRUD/grades/attendance, CSV/PDF/backup, API auth guard)
└── web_app.py                 # FastAPI academic portal with X-API-Key protection
```

#### 8.6.5 Architecture
```mermaid
flowchart TB
    subgraph Clients["User Interfaces"]
        WEB["FastAPI Portal (web_app.py)<br/>X-API-Key Header Guard"]
        CLI["CLI Runner (main.py --demo)"]
        TK["Tkinter Desktop Form (src/gui.py)<br/>main.py --gui"]
    end

    subgraph Repo["StudentDatabase (src/database.py)"]
        VAL["validate_student() & Input Checks"]
        DIALECT["Dialect Adapter<br/>self._placeholder ('?' vs '%s')<br/>Conditional SQLite/MySQL DDL"]
        EXP["Exporters & Backup<br/>export_csv() · import_csv()<br/>generate_pdf_report() (ReportLab)<br/>backup_sqlite() (shutil.copy2)"]
    end

    subgraph Backends["Storage & Output Artifacts"]
        SQLITE[("SQLite (Default)<br/>data/students.db or :memory:")]
        MYSQL[("MySQL (Optional)<br/>mysql.connector via DB_* env vars")]
        PDF["outputs/student_report.pdf"]
    end

    WEB --> Repo
    CLI --> Repo
    TK --> Repo
    Repo --> VAL --> DIALECT
    DIALECT -->|"backend='sqlite'"| SQLITE
    DIALECT -.->|"backend='mysql'"| MYSQL
    Repo --> EXP --> PDF
```

#### 8.6.6 Execution Workflow
1. **Connection & Dialect Setup:** `StudentDatabase(backend, sqlite_path)` normalizes `self.backend`, connects to SQLite (or MySQL if `backend="mysql"` and `DB_PASSWORD` is set in `os.environ`), sets `self._placeholder = "?" if self.backend == "sqlite" else "%s"`, and runs `initialize_schema()` to create `students`, `courses`, `attendance`, and `grades`.
2. **Demo Seeding (`seed_demo_data`):** Registers 3 courses (`CS101`, `DS201`, `DB301`), inserts 4 students (`101` Rahul Sharma, `102` Amit Verma, `103` Priya Singh, `104` Neha Gupta with synthetic `000000xxxx` phone numbers), records 5 course grades, and records 7 attendance entries.
3. **Performance & Report Generation:** `list_students()` queries matching students and enriches each row with `student_performance(sid)` (`avg_score` and `attendance_pct`). Calling `generate_pdf_report()` draws a formatted tabular report onto a ReportLab `Canvas` and saves `outputs/student_report.pdf`.

#### 8.6.7 Python Concepts Demonstrated
- **Database Dialect Abstraction (`src/database.py` lines 47–148):**
  - By storing `p = self._placeholder` (`"?"` vs. `"%s"`) and interpolating `f"INSERT INTO students ... VALUES ({p},{p},{p},{p},{p})"` while passing user data strictly as the second tuple argument to `cur.execute(sql, params)`, `StudentDatabase` supports both `sqlite3` and `mysql.connector` without duplicating CRUD methods or risking SQL injection.

#### 8.6.8 Important Source-Code Walkthrough
- **projects/06-student-database-manager/src/database.py:**
  - `_connect(self)` (lines 51–71): Demonstrates lazy optional dependency importing (`import mysql.connector`) and fail-fast environment validation (`if password is None: raise EnvironmentError("DB_PASSWORD environment variable not set...")`).
  - `student_performance(self, student_id: int)` (lines 212–222): Computes mean grade score and attendance rate (`sum(1 for s in att if s in ("PRESENT", "LATE")) / len(att)`).
  - `generate_pdf_report(self, output_path: Path) -> Path` (lines 254–278): Uses ReportLab to render a multi-row student summary PDF at coordinates starting at `y = 690`, decrementing `y -= 16` per student and calling `c.showPage()` if `y < 60`.
- **projects/06-student-database-manager/src/gui.py:**
  - Fixes the original notebook's form-clearing bug by placing `for ent in entries.values(): ent.delete(0, tk.END)` inside `save_data()` immediately after `db.insert_student(student)` (lines 43–44).

#### 8.6.9 Database Documentation
```mermaid
erDiagram
    STUDENTS ||--o{ ATTENDANCE : "has_attendance"
    STUDENTS ||--o{ GRADES : "earns_grades"
    COURSES ||--o{ ATTENDANCE : "tracks_course"
    COURSES ||--o{ GRADES : "evaluates_course"
    STUDENTS {
        INT id PK "Positive integer e.g. 101"
        VARCHAR_80 name "NOT NULL"
        VARCHAR_60 city "NOT NULL"
        VARCHAR_20 phone "NOT NULL"
        VARCHAR_100 email "UNIQUE NOT NULL"
    }
    COURSES {
        VARCHAR_20 course_code PK "e.g. CS101"
        VARCHAR_100 title "NOT NULL"
    }
    ATTENDANCE {
        INTEGER record_id PK "AUTOINCREMENT / AUTO_INCREMENT"
        INT student_id FK "Logical FK to students.id"
        VARCHAR_20 course_code FK "Logical FK to courses.course_code"
        TEXT date "YYYY-MM-DD"
        VARCHAR_12 status "PRESENT | ABSENT | LATE"
    }
    GRADES {
        INTEGER grade_id PK "AUTOINCREMENT / AUTO_INCREMENT"
        INT student_id FK "Logical FK to students.id"
        VARCHAR_20 course_code FK "Logical FK to courses.course_code"
        REAL score "0.0 to 100.0"
        TEXT recorded_at "YYYY-MM-DD HH:MM:SS"
    }
```

#### 8.6.10 API Documentation
All `/api/*` endpoints in  enforce `Depends(require_api_key)` (`X-API-Key: local-student-demo-key` or `STUDENT_PORTAL_API_KEY`):

| Method | Endpoint Path | Auth Guard | Parameters | Success Response (`200 OK`) | Error Responses |
| :---: | :--- | :---: | :--- | :--- | :--- |
| `GET` | `/` | None | None | `HTMLResponse` (Academic Management Portal UI) | — |
| `GET` | `/api/overview` | `X-API-Key` | Query: `q: str = ""` | JSON: `{"summary": {...}, "students": [...]}` | `401 Unauthorized` |
| `POST` | `/api/students` | `X-API-Key` | Body (`AddStudentRequest`): `student_id`, `name`, `city`, `phone`, `email` | JSON: `{"status": "created"}` | `400 Bad Request`, `401` |
| `POST` | `/api/grades` | `X-API-Key` | Body (`GradeRequest`): `student_id`, `course_code`, `score` | JSON: `{"status": "recorded"}` | `400 Bad Request`, `401` |
| `POST` | `/api/attendance` | `X-API-Key` | Body (`AttendanceRequest`): `student_id`, `course_code`, `status` | JSON: `{"status": "recorded"}` | `400 Bad Request`, `401` |
| `GET` | `/api/export/csv` | `X-API-Key` | None | `PlainTextResponse` (CSV string with headers) | `401 Unauthorized` |
| `GET` | `/api/export/pdf` | `X-API-Key` | None | `FileResponse` (`application/pdf`, `student_report.pdf`) | `401 Unauthorized` |

#### 8.6.11 Installation and Execution
```bash
# 1. Headless CLI Demo (creates outputs/demo_students.db, outputs/student_report.pdf, outputs/students_backup.db)
(cd projects/06-student-database-manager && python main.py --demo)

# 2. Launch FastAPI Web Portal on http://127.0.0.1:8000
(cd projects/06-student-database-manager && uvicorn web_app:app --reload)

# 3. Download CSV and PDF exports via authenticated curl (required due to X-API-Key guard on /api/export/*)
curl -H "X-API-Key: local-student-demo-key" http://127.0.0.1:8000/api/export/csv
curl -H "X-API-Key: local-student-demo-key" http://127.0.0.1:8000/api/export/pdf -o student_report.pdf
```

#### 8.6.12 Testing
- **Test File:**  (`TestStudentDatabase(unittest.TestCase)`)
- **Verified Test Cases (3/3 Passing in 0.153s on 2026-11-29):**
  1. `test_crud_duplicate_protection_and_performance`: Inserts a student, verifies duplicate insert raises `ValueError`, records a grade (`92.0`) and 2 attendance rows (`PRESENT`, `ABSENT`), and verifies `avg_score == 92.0` and `attendance_pct == 50.0`.
  2. `test_csv_export_import_pdf_and_backup`: Seeds demo data, verifies `"Rahul Sharma"` in `export_csv()`, generates `report.pdf` and asserts `st_size > 500` bytes, and verifies `backup_sqlite()` creates `backup.db`.
  3. `test_api_auth_guard_rejects_unauthenticated`: Verifies `require_api_key(None)` raises `HTTPException(status_code=401)` and `require_api_key(API_TOKEN)` returns `None`.
- **Known Testing Gaps:** Live MySQL connectivity (`backend="mysql"`), `import_csv()`, `update_email()`, and `delete_student()` are implemented in `src/database.py` but not exercised in `test_database.py`.

#### 8.6.13 Security
- **Implemented Controls:** Zero hardcoded database credentials (`DB_PASSWORD` required from environment when `backend="mysql"`); parameterized SQL placeholders (`?` and `%s`) on all queries; `X-API-Key` authentication with `hmac.compare_digest()` on all `/api/*` routes; synthetic `000000xxxx` demo phone numbers.
- **Limitations:** As noted in Section 4.4 `D-04`, the HTML header links `<a href="/api/export/csv">` and `<a href="/api/export/pdf">` do not pass the `X-API-Key` header on direct browser click; authenticated callers should use `curl -H "X-API-Key: ..."` or JS `fetch()`.

#### 8.6.14 Limitations and Future Improvements
- **Current Limitations:** `list_students()` calls `student_performance(sid)` inside a Python loop ($N+1$ query pattern); `delete_student()` deletes from `students` without cascading deletes to `grades` or `attendance`; `main.py` does not expose a `--backend mysql` CLI argument (`D-05`).
- **Proposed Future Enhancements:** Replace the $N+1$ loop in `list_students()` with a single `LEFT JOIN` query, add `ON DELETE CASCADE` foreign keys, and change the CSV/PDF export buttons in `web_app.py` to JavaScript `fetch()` blob downloads that include the `X-API-Key` header.

#### 8.6.15 Learning Outcomes
- Writing portable Python database layers that support both embedded SQLite and client-server MySQL.
- Generating business PDF reports programmatically with ReportLab.

#### 8.6.16 Interview Preparation (Project 06)
1. **Q (Beginner): Why does SQLite use `?` for parameterized queries while `mysql-connector-python` uses `%s`, and how does `StudentDatabase` handle both?**
   - **A:** Python's DB-API 2.0 (PEP 249) allows drivers to use different `paramstyle` conventions (`qmark` `?` in `sqlite3` vs. `format` `%s` in `mysql.connector`). `StudentDatabase.__init__()` sets `self._placeholder = "?" if self.backend == "sqlite" else "%s"` and constructs the placeholder markers with `p = self._placeholder` while always passing user values in the parameter tuple to `cur.execute(query, params)`.
2. **Q (Intermediate): What is the $N+1$ query problem in `StudentDatabase.list_students()`, and how would you refactor it?**
   - **A:** `list_students()` runs 1 `SELECT` query to fetch $N$ students and then calls `self.student_performance(sid)` for each student, executing $2N$ additional queries against `grades` and `attendance`. It can be refactored into a single query using subqueries or `LEFT JOIN`s grouped by `students.id`.

### 8.7 Project 07 — NBA Player Data Analysis



#### 8.7.1 Project Identity
- **Project Number:** `07`
- **Official Project Name:** NBA Player Roster & Salary Analytics
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 19–20, 30, 45–71).
- **Purpose:** Clean, impute, aggregate, and visualize the historical NBA player dataset (`data/nba.csv`, 458 raw rows $\to$ 457 valid player records) through both a reproducible headless CLI pipeline (`main.py`) and an interactive Streamlit explorer (`app.py`).
- **Problem Statement:** In `Panda.ipynb`, the NBA data cleaning steps triggered Pandas 2.x chained-assignment warnings (`go1["Salary"].fillna(AS, inplace=True)`), included a completely blank trailing CSV row that distorted row counts if not dropped first, and produced no saved visual charts or JSON summary artifacts.
- **Project Category:** Category B — Data Analysis & Visualization
- **Application Type:** Streamlit Analytics Dashboard (`app.py`) + Headless CLI Pipeline (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0` + Part 2 Seaborn `hue=` Fix; 2/2 unit tests passing).

#### 8.7.2 Features
- **Core Features (Implemented in `src/analysis.py`, `main.py`, and `app.py`):**
  - Non-destructive data auditing and cleaning (`clean_nba_data(df)`):
    - Drops completely empty rows (`df.dropna(how="all").copy()`), removing the 1 trailing blank row (`458 -> 457` rows).
    - Computes mean salary across non-null player records (`$4,842,684.11`) and imputes the 11 remaining missing `Salary` cells via direct column assignment (`cleaned["Salary"] = cleaned["Salary"].fillna(mean_salary)`).
    - Fills the 84 remaining missing `College` cells with `"Not Listed"`.
    - Deduplicates records (`cleaned.drop_duplicates()`) and verifies `remaining_missing_cells == 0`.
  - Statistical summary dictionary exported to `outputs/nba_summary.json` (`raw_rows: 458`, `cleaned_rows: 457`, `raw_missing_cells: 104`, `remaining_missing_cells: 0`, `duplicate_rows_detected: 0`, `mean_salary_used_for_imputation: 4842684.11`, `median_salary: 2869440.0`, `mean_age: 26.94`, `unique_teams: 30`, `players_over_30: 91`, `texas_players_under_25: 2`).
  - Three 150-DPI Seaborn/Matplotlib visualizations saved to `outputs/`:
    1. `top10_team_payroll.png`: Horizontal bar chart (`sns.barplot` with `hue=team_payroll.index, palette="Blues_r", legend=False`) of the top 10 NBA teams by total payroll in USD Millions.
    2. `salary_by_position.png`: Boxplot (`sns.boxplot` with `hue="Position", palette="Set2", legend=False`) of player salary distributions across positions (`PG`, `SG`, `SF`, `PF`, `C`).
    3. `top10_colleges.png`: Horizontal bar chart (`sns.barplot` with `hue=colleges.index, palette="viridis", legend=False`) of the top 10 colleges by NBA player count (excluding `"Not Listed"`).
  - Interactive 3-tab Streamlit dashboard (`app.py`) with sidebar filters (`Teams`, `Positions`, `Age Range`), 4 KPI metrics, player text search, head-to-head player comparison table, position salary boxplot, and filtered CSV download button.

#### 8.7.3 Technology Stack
| Library / Module | Purpose in Project 07 |
| :--- | :--- |
| `pandas` (`>=2.0.0`) | CSV loading, null auditing (`isnull().sum().sum()`), `dropna(how="all")`, `fillna()`, `groupby("Team")["Salary"].sum()`, `value_counts()`, and `to_csv()`. |
| `matplotlib` (`>=3.7.0`) | Headless `Agg` backend chart rendering (`fig.savefig(..., dpi=150)`) and figure lifecycle management (`plt.close(fig)`). |
| `seaborn` (`>=0.13.0`) | Styled statistical plots (`sns.set_theme(style="whitegrid")`, `sns.barplot`, `sns.boxplot`). |
| `streamlit` (`>=1.32.0`) | Interactive web dashboard (`@st.cache_data`, `st.multiselect`, `st.slider`, `st.tabs`, `st.dataframe`, `st.pyplot`, `st.download_button`). |

#### 8.7.4 Directory Structure
```text
projects/07-nba-player-data-analysis/
├── README.md                  # Project overview, embedded charts & usage commands
├── app.py                     # Streamlit interactive dashboard
├── data/
│   └── nba.csv                # Source dataset (458 rows × 9 columns)
├── main.py                    # Headless batch pipeline entry point
├── outputs/
│   ├── nba_summary.json       # Executed pipeline summary metrics
│   ├── salary_by_position.png # Executed boxplot
│   ├── top10_colleges.png     # Executed horizontal bar chart
│   └── top10_team_payroll.png # Executed horizontal bar chart
├── requirements.txt           # pandas, numpy, matplotlib, seaborn, streamlit
├── screenshots/               # Verified copies of the 3 executed PNG charts
│   ├── salary_by_position.png
│   ├── top10_colleges.png
│   └── top10_team_payroll.png
├── src/
│   ├── __init__.py
│   └── analysis.py            # load_nba_data, clean_nba_data, generate_visualizations, run_pipeline
└── tests/
    └── test_analysis.py       # 2 unit tests
```

#### 8.7.5 Architecture
```mermaid
flowchart LR
    CSV[("data/nba.csv<br/>(458 rows × 9 cols · 104 nulls)")] --> LOAD["load_nba_data()"]
    LOAD --> CLEAN["clean_nba_data()<br/>1. dropna(how='all') -> 457 rows<br/>2. Salary.fillna(mean=$4,842,684.11)<br/>3. College.fillna('Not Listed')"]
    CLEAN --> JSON["outputs/nba_summary.json"]
    CLEAN --> VIZ["generate_visualizations()<br/>(Matplotlib Agg + Seaborn)"]
    VIZ --> PNG["outputs/*.png<br/>top10_team_payroll.png<br/>salary_by_position.png<br/>top10_colleges.png"]
    CLEAN --> ST["Streamlit Dashboard (app.py)<br/>@st.cache_data · Filters · Head-to-Head · CSV Export"]
```

#### 8.7.6 Execution Workflow
1. **Ingestion (`load_nba_data`):** Verifies `data/nba.csv` exists (raising `FileNotFoundError` otherwise) and returns `pd.read_csv(csv_path)`.
2. **Audit & Imputation (`clean_nba_data`):** Records raw dimensions (`458` rows, `104` missing cells across all columns: 1 blank row accounting for 9 missing cells, plus 84 additional missing `College` values and 11 additional missing `Salary` values), drops the all-null trailing row, imputes `Salary` with the mean (`4842684.11`) and `College` with `"Not Listed"`, and computes the 11 summary statistics.
3. **Visualization & Export (`run_pipeline`):** Calls `generate_visualizations()` to render and close all 3 figures at 150 DPI, appends `charts_generated` to `summary`, writes `outputs/nba_summary.json`, and prints the JSON to stdout.

#### 8.7.7 Python Concepts Demonstrated
- **Avoiding Pandas Chained-Assignment Warnings (`src/analysis.py` lines 31–34):**
  - *Beginner explanation:* Modifying a slice of a Pandas table in place (`df["col"].fillna(..., inplace=True)`) can fail or trigger warnings in modern Pandas because Pandas might be working on a temporary copy. Assigning the result back (`cleaned["Salary"] = cleaned["Salary"].fillna(mean_salary)`) on an explicit `.copy()` is safe and predictable.
  - *Technical explanation:* Pandas 2.0+ deprecates `Series.fillna(..., inplace=True)` under Copy-on-Write (CoW) semantics. `clean_nba_data()` creates `cleaned = df.dropna(how="all").copy()` and uses functional column assignment.
- **Compound Boolean Masking (`src/analysis.py` lines 48–50):**
  - `int(((cleaned["College"] == "Texas") & (cleaned["Age"] < 25)).sum())` uses parenthesized bitwise `&` over Pandas boolean Series to reproduce the exact multi-condition filter from `Panda.ipynb` Cell 51 (`texas_players_under_25: 2`).

#### 8.7.8 Important Source-Code Walkthrough
- **projects/07-nba-player-data-analysis/src/analysis.py:**
  - `clean_nba_data(df: pd.DataFrame) -> tuple[pd.DataFrame, Dict[str, Any]]` (lines 25–53).
  - `generate_visualizations(df: pd.DataFrame, output_dir: Path) -> list[Path]` (lines 56–101): Passes explicit `hue=` and `legend=False` to all `sns.barplot` and `sns.boxplot` calls so Seaborn 0.13/0.14+ emits zero `FutureWarning`s.
- **projects/07-nba-player-data-analysis/app.py:**
  - `get_data()` decorated with `@st.cache_data` (lines 16–19) caches the cleaned DataFrame across Streamlit widget interactions.

#### 8.7.9 Database Documentation
Not applicable (Project 07 operates on `data/nba.csv` and outputs `outputs/nba_summary.json` and PNG charts).

#### 8.7.10 API Documentation
Not applicable (Project 07 provides a Streamlit UI and CLI pipeline rather than a REST API).

#### 8.7.11 Installation and Execution
```bash
# Headless CLI batch pipeline (generates outputs/nba_summary.json and 3 PNG charts)
(cd projects/07-nba-player-data-analysis && python main.py)

# Interactive Streamlit Dashboard (requires streamlit installed)
(cd projects/07-nba-player-data-analysis && streamlit run app.py)
```

#### 8.7.12 Testing
- **Test File:**  (`TestNBAAnalysis(unittest.TestCase)`)
- **Verified Test Cases (2/2 Passing in 0.490s on 2026-11-29):**
  1. `test_load_and_clean`: Verifies raw shape `(458, 9)`, `cleaned_rows == 457`, `remaining_missing_cells == 0`, and zero nulls in `cleaned["Salary"]`.
  2. `test_pipeline_creates_charts`: Runs `run_pipeline()` into a `TemporaryDirectory` and verifies all 3 PNG chart files exist on disk.

#### 8.7.13 Security
- **Implemented Controls:** Portable `pathlib.Path` file resolution (no hardcoded user directory paths); read-only dataset loading.

#### 8.7.14 Limitations and Future Improvements
- **Current Limitations:** Imputing missing salaries with the overall league mean (`$4.84M`) does not account for player position or age; the `Height` column in `nba.csv` contains strings formatted like `"6-2"` (which in spreadsheet exports sometimes appear or sort lexically rather than numerically in inches).
- **Proposed Future Enhancements:** Parse `Height` (`"feet-inches"`) into numeric `height_inches`, and use median salary grouped by `Position` for salary imputation.

#### 8.7.15 Learning Outcomes
- Auditing and resolving multi-column missing values (`dropna(how="all")` vs. numerical/categorical `fillna()`) without mutating input DataFrames.

#### 8.7.16 Interview Preparation (Project 07)
1. **Q (Beginner): Why did `nba.csv` have 458 rows initially but 457 rows after cleaning?**
   - **A:** The final line of `nba.csv` was a trailing blank row where all 9 columns were `NaN`. Calling `df.dropna(how="all")` removes rows where *every* column is missing while preserving the 457 valid player rows that only had partial missing values in `Salary` (11 rows) or `College` (84 rows).
2. **Q (Intermediate): Why is median salary (`$2,869,440.00`) significantly lower than mean salary (`$4,842,684.11`) in the NBA dataset, and how does that affect imputation?**
   - **A:** NBA salaries are right-skewed: a small number of superstar max-contract players earn over `$20M`, pulling the arithmetic mean upward compared to the median (`50th` percentile) player. Imputing missing values with the mean preserves the sample mean of the observed salaries, whereas median imputation is more robust to high-earner outliers.

### 8.8 Project 08 — Airline Flight Delay Analysis



#### 8.8.1 Project Identity
- **Project Number:** `08`
- **Official Project Name:** US Airline Flight Delay Insights (2003–2016)
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 17–43) and  (Cells 17–19).
- **Purpose:** Analyze 4,408 monthly US airport flight-operations records spanning 2003–2016 (`52,445,768` total flights across `29` major airports) to quantify overall on-time vs. delay rates, compare the 5 FAA reported delay causes, rank airports by total delayed flights, and track seasonal and annual delay trends.
- **Problem Statement:** Both `Panda.ipynb` and `Panda (2).ipynb` hardcoded a local Windows user path (`<LOCAL_USER_DIR>/Downloads\airlines.csv`) that failed on every other machine, and stopped at basic `.info()`, `.dtypes`, and `.rename()` calls without computing delay rates or visualizations.
- **Project Category:** Category B — Data Analysis & Visualization
- **Application Type:** Streamlit Analytics Dashboard (`app.py`) + Headless CLI Pipeline (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0` + Part 2 Seaborn `hue=` Fix; 2/2 unit tests passing).

#### 8.8.2 Features
- **Core Features (Implemented in `src/analysis.py`, `main.py`, and `app.py`):**
  - Portable CSV loading (`load_airlines_data(csv_path)`) with column normalization (`df.rename(columns={"Airport.Code": "Airport_Code"})`, preserving the exact rename from `Panda.ipynb` Cell 38).
  - Multi-year operational aggregation (`compute_summary(df)`) exported to `outputs/airlines_summary.json`:
    - `rows: 4408`, `columns: 24`, `missing_values: 0`, `duplicate_rows: 0`, `unique_airports: 29`, `year_range: [2003, 2016]`.
    - `total_flights: 52,445,768`, `delayed_flights: 10,588,018`, `cancelled_flights: 941,364`.
    - `on_time_rate_pct: 77.78%`, `delay_rate_pct: 20.19%`.
    - `top_delayed_airport: "ATL"` (`1,052,410` delayed flights).
    - `delay_causes_total`: **National Aviation System** (`4,207,790`), **Late Aircraft** (`3,478,260`), **Carrier** (`2,532,980`), **Weather** (`344,780`), **Security** (`24,577`).
  - Three 150-DPI visualizations saved to `outputs/`:
    1. `top10_delayed_airports.png`: Vertical bar chart (`sns.barplot` with `hue=airport_delays.index, palette="Reds_r", legend=False`) of the top 10 US airports by total delayed flights (in thousands).
    2. `delay_causes_breakdown.png`: Horizontal bar chart (`causes.plot(kind="barh")`) of total delays by primary cause (in millions).
    3. `yearly_delay_rate_trend.png`: Line chart (`ax.plot(..., marker="o")`) of annual flight delay percentage from 2003 to 2016.
  - Interactive Streamlit dashboard (`app.py`) with multi-airport selector, year-range slider (`2003–2016`), KPI metrics, delay-cause bar chart, seasonal monthly (`Time.Month` 1–12) delay-rate trend chart, and filtered CSV export.

#### 8.8.3 Technology Stack
| Library / Module | Purpose in Project 08 |
| :--- | :--- |
| `pandas` (`>=2.0.0`) | Ingestion of `airlines.csv` (4,408 rows $\times$ 24 columns), `rename()`, `groupby("Airport_Code")`, `groupby("Time.Year")`, and `groupby("Time.Month")`. |
| `matplotlib` & `seaborn` | Rendering `top10_delayed_airports.png`, `delay_causes_breakdown.png`, and `yearly_delay_rate_trend.png`. |
| `streamlit` (`>=1.32.0`) | Interactive filtering and seasonal analysis dashboard (`app.py`). |

#### 8.8.4 Directory Structure
```text
projects/08-airline-flight-delay-analysis/
├── README.md                          # Project overview, embedded charts & run commands
├── app.py                             # Streamlit interactive dashboard
├── data/
│   └── airlines.csv                   # Source dataset (4,408 rows × 24 columns)
├── main.py                            # Headless batch pipeline
├── outputs/
│   ├── airlines_summary.json          # Executed pipeline summary metrics
│   ├── delay_causes_breakdown.png     # Executed horizontal bar chart
│   ├── top10_delayed_airports.png     # Executed bar chart
│   └── yearly_delay_rate_trend.png    # Executed line chart
├── requirements.txt                   # pandas, numpy, matplotlib, seaborn, streamlit
├── screenshots/                       # Verified copies of the 3 executed PNG charts
│   ├── delay_causes_breakdown.png
│   ├── top10_delayed_airports.png
│   └── yearly_delay_rate_trend.png
├── src/
│   ├── __init__.py
│   └── analysis.py                    # DELAY_CAUSE_COLS, load_airlines_data, compute_summary, generate_visualizations, run_pipeline
└── tests/
    └── test_analysis.py               # 2 unit tests
```

#### 8.8.5 Architecture
```mermaid
flowchart LR
    CSV[("data/airlines.csv<br/>(4,408 rows × 24 cols · 29 airports)")] --> LOAD["load_airlines_data()<br/>Rename Airport.Code -> Airport_Code"]
    LOAD --> SUM["compute_summary()<br/>52.4M flights · 77.78% on-time · 20.19% delayed<br/>Top airport: ATL · 5 FAA Delay Causes"]
    SUM --> JSON["outputs/airlines_summary.json"]
    LOAD --> VIZ["generate_visualizations()"]
    VIZ --> PNG["outputs/*.png<br/>top10_delayed_airports.png<br/>delay_causes_breakdown.png<br/>yearly_delay_rate_trend.png"]
    LOAD --> ST["Streamlit Dashboard (app.py)<br/>Airport & Year Filters · Monthly Seasonality · CSV Export"]
```

#### 8.8.6 Execution Workflow
1. **Data Loading (`load_airlines_data`):** Reads `data/airlines.csv` via `pd.read_csv(csv_path)` and renames `Airport.Code` to `Airport_Code`.
2. **Metric Computation (`compute_summary`):** Sums total flights (`52,445,768`), delayed flights (`10,588,018`), cancelled flights (`941,364`), and on-time flights (`40,792,299`), computes overall percentages (`77.78%` on-time, `20.19%` delayed), maps the 5 delay-cause columns defined in `DELAY_CAUSE_COLS`, and identifies the top delayed airport (`ATL` with `1,052,410` delayed flights) via `df.groupby("Airport_Code")["Statistics.Flights.Delayed"].sum().sort_values(ascending=False)`.
3. **Chart Generation (`generate_visualizations`):** Renders and saves the 3 PNG charts to `outputs/` and writes `outputs/airlines_summary.json`.

#### 8.8.7 Python Concepts Demonstrated
- **Dictionary Mapping of Verbose Column Names (`src/analysis.py` lines 22–28, 43–45):**
  - `DELAY_CAUSE_COLS` maps clean display labels (`"Carrier"`, `"Late Aircraft"`, `"National Aviation System"`, `"Weather"`, `"Security"`) to the dataset's dot-separated column headers (`"Statistics.# of Delays.Carrier"`, etc.), enabling a concise dictionary comprehension `{label: int(df[col].sum()) for label, col in DELAY_CAUSE_COLS.items()}`.
- **Weighted Rate Aggregation Across Grouped Sums (`src/analysis.py` lines 100–103):**
  - Instead of averaging monthly delay percentages (which would weight small airports equally with major hubs), `yearly` sums `Statistics.Flights.Delayed` and `Statistics.Flights.Total` per year first and then divides `100.0 * yearly["Statistics.Flights.Delayed"] / yearly["Statistics.Flights.Total"]`.

#### 8.8.8 Important Source-Code Walkthrough
- **projects/08-airline-flight-delay-analysis/src/analysis.py:**
  - `load_airlines_data(csv_path: Path) -> pd.DataFrame` (lines 31–36).
  - `compute_summary(df: pd.DataFrame) -> Dict[str, Any]` (lines 39–65).
  - `generate_visualizations(df: pd.DataFrame, output_dir: Path) -> list[Path]` (lines 68–115).

#### 8.8.9 Database Documentation
Not applicable (uses `data/airlines.csv` and outputs `outputs/airlines_summary.json`).

#### 8.8.10 API Documentation
Not applicable (provides Streamlit `app.py` and CLI `main.py`).

#### 8.8.11 Installation and Execution
```bash
# Headless CLI batch pipeline
(cd projects/08-airline-flight-delay-analysis && python main.py)

# Interactive Streamlit Dashboard
(cd projects/08-airline-flight-delay-analysis && streamlit run app.py)
```

#### 8.8.12 Testing
- **Test File:**  (`TestAirlineAnalysis(unittest.TestCase)`)
- **Verified Test Cases (2/2 Passing in 0.479s on 2026-11-29):**
  1. `test_load_and_summary`: Verifies `"Airport_Code" in df.columns`, `rows == 4408`, `missing_values == 0`, and `unique_airports > 20` (`29`).
  2. `test_pipeline_generates_charts`: Verifies `run_pipeline()` creates all 3 PNG charts.

#### 8.8.13 Security
- **Implemented Controls:** Eliminated hardcoded Windows user paths (`<LOCAL_USER_DIR>/Downloads\airlines.csv`) from code and outputs, replacing them with `Path(__file__).parent / "data" / "airlines.csv"`.

#### 8.8.14 Limitations and Future Improvements
- **Current Limitations:** Ranks top delayed airports by *absolute* delayed flight count (`ATL`, `ORD`, `DFW`—which are also the highest-traffic hubs) rather than by *percentage* of flights delayed (`delayed / total`).
- **Proposed Future Enhancements:** Add a per-airport delay-rate (`%`) ranking alongside total delayed flight volume, and analyze `Statistics.Minutes Delayed.*` columns to compute average delay duration per delayed flight.

#### 8.8.15 Learning Outcomes
- Computing volume-weighted rates (`sum(delayed) / sum(total)`) across multi-year panel datasets.

#### 8.8.16 Interview Preparation (Project 08)
1. **Q (Beginner): Why did the original notebook's `pd.read_csv()` call fail when moved to another machine, and how did Project 08 fix it?**
   - **A:** The original notebook passed an absolute Windows user path pointing to the author's local `Downloads` directory. Project 08 resolves paths relative to the script's own location via `Path(__file__).parent / "data" / "airlines.csv"`, which works identically on Linux, macOS, and Windows.
2. **Q (Data Analysis): Why is `ATL` (Hartsfield-Jackson Atlanta) #1 in `top10_delayed_airports.png`, and what additional metric would you check before concluding `ATL` is the most delay-prone airport?**
   - **A:** `top10_delayed_airports.png` sums total delayed flights (`Statistics.Flights.Delayed`), which correlates strongly with total flight volume (`ATL` is the busiest US hub). To measure operational reliability independent of airport size, you should also compute each airport's delay rate (`SUM(Delayed) / SUM(Total)`).

### 8.9 Project 09 — Solar Power Generation Prediction



#### 8.9.1 Project Identity
- **Project Number:** `09`
- **Official Project Name:** Solar Power Generation Prediction (Regression)
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 1–31).
- **Purpose:** Predict photovoltaic solar power output (`generated_power_kw`) from 20 meteorological and solar-geometry features (`data/solarpowergeneration.csv`, 4,213 rows) using a leakage-free supervised regression pipeline that compares **Linear Regression** and **Ridge Regression** (plus **Random Forest Regressor** when `scikit-learn` is installed) and provides an exact **NumPy Ordinary Least Squares (OLS) / Ridge** fallback (`src/fallback_ols.py`).
- **Problem Statement:** `ML.ipynb` Cell 1 crashed with a `NameError` due to a leftover car-price snippet (`predicted_price`), Cell 20 omitted parentheses on `plt.show`, and the notebook lacked RMSE evaluation, residual diagnostic plots, standardized feature-importance rankings, or an interactive prediction interface.
- **Project Category:** Category C — Machine Learning (Supervised Regression)
- **Application Type:** Streamlit ML Dashboard (`app.py`) + Headless CLI Pipeline (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0`; 1/1 unit test passing).

#### 8.9.2 Features
- **Core Features (Implemented in `src/model.py`, `src/fallback_ols.py`, `main.py`, and `app.py`):**
  - Leakage-free 80/20 train/test split (`3,370` train samples, `843` test samples, `random_state=42`) with `StandardScaler` fit strictly on `X_train` (`fit_transform(X_train)`) and applied to `X_test` (`transform(X_test)`).
  - Multi-model comparison dictionary (`model_comparison` in `outputs/solar_metrics.json`):
    - **LinearRegression** (reference model): Train MAE `392.4212 kW`, Train RMSE `508.6379 kW`, Train $R^2 = 0.7030$; **Test MAE `391.7927 kW`, Test MSE `257,589.0577`, Test RMSE `507.5323 kW`, Test $R^2 = 0.7180$**.
    - **Ridge(alpha=10.0)**: Train MAE `392.7866 kW`, Train RMSE `508.7308 kW`, Train $R^2 = 0.7029$; **Test MAE `391.2846 kW`, Test RMSE `506.9692 kW`, Test $R^2 = 0.7186$**.
    - **RandomForest(n=100)**: Trained and evaluated automatically when `scikit-learn` is installed.
  - Dual-backend execution: uses `scikit-learn` when available (`backend: "scikit-learn"`) and transparently falls back to exact closed-form NumPy implementations (`backend: "numpy-ols-fallback"` in `src/fallback_ols.py`).
  - Top standardized linear regression coefficient extraction (`top_standardized_features`):
    1. `angle_of_incidence`: `-400.9907` kW per 1 SD
    2. `azimuth`: `-399.3855` kW per 1 SD
    3. `shortwave_radiation_backwards_sfc`: `+344.5586` kW per 1 SD
    4. `wind_speed_900_mb`: `-296.7019` kW per 1 SD
    5. `wind_speed_10_m_above_gnd`: `+161.8712` kW per 1 SD
  - Non-negative single-sample inference API (`predict(sample_features) -> float`) clamping predictions at `0.0 kW` (`round(max(0.0, pred), 2)`).
  - Three diagnostic charts generated by `_generate_charts()`:
    1. `target_distribution.png`: Histogram + KDE of `generated_power_kw`.
    2. `actual_vs_predicted_and_residuals.png`: Side-by-side 2-panel figure showing Actual vs. Predicted scatter (with red dashed ideal-fit line) and Residual (`Actual - Predicted`) vs. Predicted scatter.
    3. `top_feature_coefficients.png`: Horizontal bar chart of top 10 standardized coefficients (green for positive, red for negative).

#### 8.9.3 Technology Stack
| Library / Module | Purpose in Project 09 |
| :--- | :--- |
| `scikit-learn` (`>=1.3.0`) | Primary backend: `train_test_split`, `StandardScaler`, `LinearRegression`, `Ridge(alpha=10.0)`, `RandomForestRegressor(n_estimators=100, random_state=42)`. |
| `numpy` (`>=1.24.0`) | Array math, metrics calculation (`_regression_metrics`), and exact fallback estimators (`NumpyStandardScaler`, `NumpyLinearRegression` via `np.linalg.lstsq`, `NumpyRidgeRegression` via `np.linalg.solve`). |
| `pandas`, `matplotlib`, `seaborn` | Data loading (`solarpowergeneration.csv`), diagnostic plotting, and JSON report generation. |
| `streamlit` (`>=1.32.0`) | Interactive 20-feature prediction form and model comparison dashboard (`app.py`). |

#### 8.9.4 Directory Structure
```text
projects/09-solar-power-generation-prediction/
├── README.md                                      # Project overview & regression metrics
├── app.py                                         # Streamlit ML dashboard
├── data/
│   └── solarpowergeneration.csv                   # 4,213 rows × 21 columns (20 features + target)
├── main.py                                        # Headless training, evaluation & sample prediction CLI
├── outputs/
│   ├── actual_vs_predicted.png                    # Retained v1 single-panel scatter plot (see Discrepancy D-10)
│   ├── actual_vs_predicted_and_residuals.png      # v2 2-panel Actual vs. Predicted + Residuals chart
│   ├── solar_metrics.json                         # Complete train/test metrics & top standardized coefficients
│   ├── target_distribution.png                    # Histogram + KDE of generated_power_kw
│   └── top_feature_coefficients.png               # Top 10 standardized linear regression coefficients
├── requirements.txt                               # pandas, numpy, matplotlib, seaborn, scikit-learn, streamlit
├── screenshots/                                   # Verified copies of the 4 PNG charts
├── src/
│   ├── __init__.py
│   ├── fallback_ols.py                            # NumpyStandardScaler, NumpyLinearRegression, NumpyRidgeRegression
│   └── model.py                                   # SolarPowerPredictor, _regression_metrics, TARGET_COL
└── tests/
    └── test_model.py                              # 1 comprehensive end-to-end unit test
```

#### 8.9.5 Architecture
```mermaid
flowchart TB
    CSV[("data/solarpowergeneration.csv<br/>(4,213 rows × 21 cols)")] --> SPLIT["80/20 Train/Test Split<br/>(3,370 train / 843 test · random_state=42)"]
    SPLIT --> SCALE["StandardScaler<br/>fit_transform(X_train) ONLY<br/>transform(X_test)"]
    SCALE --> TRY{"scikit-learn installed?"}
    TRY -->|"Yes (backend='scikit-learn')"| SK["LinearRegression<br/>Ridge(alpha=10.0)<br/>RandomForestRegressor(n=100)"]
    TRY -->|"No (backend='numpy-ols-fallback')"| NP["NumpyLinearRegression (np.linalg.lstsq)<br/>NumpyRidgeRegression (np.linalg.solve)"]
    SK --> EVAL["_regression_metrics()<br/>MAE · MSE · RMSE · R²"]
    NP --> EVAL
    EVAL --> OUT["outputs/solar_metrics.json<br/>+ 3 Diagnostic PNG Charts"]
    EVAL --> PRED["predictor.predict(sample_dict)<br/>max(0.0, predicted_kw)"]
```

#### 8.9.6 Execution Workflow
1. **Data Preparation:** `train_and_evaluate()` loads `solarpowergeneration.csv`, runs `.drop_duplicates().dropna()`, separates the 20 feature columns from `TARGET_COL = "generated_power_kw"`, and converts `X` and `y` to `float` NumPy arrays.
2. **Leakage-Free Split & Scaling:** Splits `(X, y)` into 80% training (`3,370` rows) and 20% test (`843` rows) using `random_state=42`. Fits the scaler (`StandardScaler` or `NumpyStandardScaler`) exclusively on `X_train`.
3. **Model Fitting & Comparison:** Fits each candidate model on `(X_train_s, y_train)`, evaluates `_regression_metrics()` (MAE, MSE, RMSE, $R^2$) on both train and test sets, selects `LinearRegression` as the reference model (`self.model`) for coefficient inspection, ranks standardized coefficients by absolute magnitude (`abs(kv[1])`), saves the 3 diagnostic charts and `outputs/solar_metrics.json`, and in `main.py` runs `predictor.predict()` on row 0 (`sample_row_actual_kw: 2531.39`, `sample_row_prediction_kw: 2777.01` under `numpy-ols-fallback`).

#### 8.9.7 Python Concepts Demonstrated
- **Closed-Form Linear Algebra in NumPy (`src/fallback_ols.py` lines 25–58):**
  - *Beginner explanation:* Linear regression finds the best-fitting line (or hyperplane) through data points by minimizing squared errors. Even without `scikit-learn`, NumPy can solve this directly using matrix math.
  - *Technical explanation:* `NumpyLinearRegression.fit()` prepends a column of ones (`X_aug = np.column_stack([np.ones(X.shape[0]), X])`) and solves $\min_{\beta} \|X_{\text{aug}}\beta - y\|_2^2$ via SVD-based least squares (`np.linalg.lstsq(X_aug, y, rcond=None)`). `NumpyRidgeRegression.fit()` centers $y$ (`y_centered = y - np.mean(y)`) so the intercept is unpenalized, forms the regularized normal equations $(X^T X + \alpha I)\beta = X^T y_{\text{centered}}$, and solves for $\beta$ via `np.linalg.solve(A, X.T @ y_centered)`.

#### 8.9.8 Important Source-Code Walkthrough
- **projects/09-solar-power-generation-prediction/src/model.py:**
  - `_regression_metrics(y_true, y_pred)` (lines 32–40): Computes `mae`, `mse`, `rmse`, and $R^2 = 1 - \frac{\sum (y - \hat{y})^2}{\sum (y - \bar{y})^2}$.
  - `SolarPowerPredictor.predict(self, sample_features: Dict[str, float]) -> float` (lines 125–134): Validates all 20 required feature names are present, orders values according to `self.feature_names`, applies `self.scaler.transform(row)`, and clamps negative linear extrapolations to `0.0` (`round(max(0.0, pred), 2)`).

#### 8.9.9 Database Documentation
Not applicable (uses `data/solarpowergeneration.csv` and outputs `outputs/solar_metrics.json`).

#### 8.9.10 API Documentation
Not applicable (exposes `SolarPowerPredictor.predict()` in Python, CLI `main.py`, and Streamlit `app.py`).

#### 8.9.11 Installation and Execution
```bash
# Headless CLI training, evaluation, and sample row prediction
(cd projects/09-solar-power-generation-prediction && python main.py)

# Interactive Streamlit ML Dashboard
(cd projects/09-solar-power-generation-prediction && streamlit run app.py)
```

#### 8.9.12 Testing
- **Test File:**  (`TestSolarPowerPredictor(unittest.TestCase)`)
- **Verified Test Cases (1/1 Passing in 0.565s on 2026-11-29):**
  1. `test_train_evaluate_and_predict`: Trains on `solarpowergeneration.csv`, asserts `rows == 4213`, `test_metrics["r2"] > 0.65` (`0.7180`), `len(charts_generated) == 3`, and verifies `predictor.predict(sample) >= 0.0`.

#### 8.9.13 Security
- **Implemented Controls:** Strict feature key validation in `predict()` (raises `ValueError` listing missing feature keys); read-only CSV ingestion.

#### 8.9.14 Limitations and Future Improvements
- **Current Limitations:** Linear and Ridge regression capture only linear additive relationships ($R^2 \approx 0.718$), whereas solar irradiance vs. power output exhibits non-linear saturation and interaction effects with cloud cover and incidence angle. Also, `numpy_train_test_split` in `fallback_ols.py` uses `np.random.RandomState(42).permutation(n)`, which produces a slightly different row permutation order than `sklearn.model_selection.train_test_split(..., random_state=42)` (both achieve $R^2 \approx 0.718$).
- **Proposed Future Enhancements:** Persist the best-performing non-linear ensemble model (`RandomForestRegressor` or Gradient Boosting) when `scikit-learn` is active, and add $k$-fold cross-validation.

#### 8.9.15 Learning Outcomes
- Preventing preprocessing data leakage by fitting `StandardScaler` strictly on `X_train`.
- Interpreting standardized regression coefficients (kW change per 1 standard deviation change in each weather feature) and residual plots.

#### 8.9.16 Interview Preparation (Project 09)
1. **Q (Beginner): Why must `StandardScaler.fit_transform()` be called only on `X_train` and `scaler.transform()` on `X_test`?**
   - **A:** If you fit the scaler on the entire dataset before splitting, the mean and standard deviation of the test set leak into the training features (preprocessing data leakage), producing overly optimistic evaluation metrics.
2. **Q (Intermediate): Why is it necessary to standardize features before ranking linear regression coefficients (`model.coef_`) by magnitude?**
   - **A:** Unstandardized regression coefficients depend on each feature's physical unit of measurement (for example, pressure in millibars around `1015` vs. precipitation in millimeters around `0.01`). Standardizing all 20 features to zero mean and unit variance ($\mu = 0, \sigma = 1$) puts every coefficient on the same scale: expected change in `generated_power_kw` per 1 standard deviation change in that feature.
3. **Q (Implementation): Why does `SolarPowerPredictor.predict()` apply `max(0.0, pred)` to the linear regression output?**
   - **A:** An unconstrained linear hyperplane can predict negative power values under extreme low-radiation or high-incidence-angle inputs, which is physically impossible for photovoltaic generation (`generated_power_kw >= 0`). Clamping at `0.0` enforces physical non-negativity.

### 8.10 Project 10 — Crop Recommendation System



#### 8.10.1 Project Identity
- **Project Number:** `10`
- **Official Project Name:** Crop Recommendation System (22-Class ML)
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 39–67).
- **Purpose:** Recommend the optimal agricultural crop among 22 balanced crop classes (`data/Crop_recommendation.csv`, 2,200 rows, 100 samples per class) from 7 soil and climate measurements (`N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`) using a stratified **CART Decision Tree Classifier** (`scikit-learn` primary + pure-NumPy Gini CART fallback `src/fallback_tree.py`).
- **Problem Statement:** In `ML.ipynb`, Cell 39 used lowercase `'crop_recommendation.csv'` (which fails on case-sensitive Linux filesystems where the file is `Crop_recommendation.csv`), Cell 62 fit the `DecisionTreeClassifier` on unscaled `x_train` while `crop_recommend()` passed `sc.transform(features)` (causing a severe train/inference feature mismatch!), Cell 63 was accidentally left as an unexecuted raw cell with a syntax typo (`accuracy_scorex_test`), and the train/test split was unstratified.
- **Project Category:** Category C — Machine Learning (Supervised Multi-Class Classification)
- **Application Type:** Streamlit ML Dashboard (`app.py`) + Parameterized CLI (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0`; 2/2 unit tests passing).

#### 8.10.2 Features
- **Core Features (Implemented in `src/model.py`, `src/fallback_tree.py`, `main.py`, and `app.py`):**
  - Stratified 80/20 train/test split (`1,760` train samples = 80 per crop; `440` test samples = 20 per crop; `random_state=42`) ensuring exact class balance in both splits.
  - Consistent preprocessing: `StandardScaler` fit on `X_train`, applied to `X_test`, and applied inside `recommend()`—fixing the original notebook's unscaled-training vs. scaled-inference bug.
  - Dual-backend CART Decision Tree training (`DecisionTreeClassifier(random_state=42)` in `scikit-learn` or `NumpyDecisionTreeClassifier(max_depth=15, min_samples_split=2, random_state=42)` in `src/fallback_tree.py`).
  - Comprehensive 22-class evaluation metrics exported to `outputs/crop_metrics.json` (verified under `numpy-cart-fallback`):
    - **Test Accuracy:** `0.9932` (`99.32%`, 437/440 test samples correct)
    - **Macro Precision:** `0.9934`
    - **Macro Recall:** `0.9932`
    - **Macro F1:** `0.9932`
  - Gini feature importance ranking (`feature_importances` in `outputs/crop_metrics.json`):
    - `P`: `0.2692`, `rainfall`: `0.2588`, `humidity`: `0.2059`, `K`: `0.1509`, `N`: `0.0977`, `temperature`: `0.0114`, `ph`: `0.0061`.
  - Domain-validated inference method (`recommend(N, P, K, temperature, humidity, ph, rainfall) -> str`) validating $0 \le \text{ph} \le 14$ and $0 \le \text{humidity} \le 100$.
  - Parameterized CLI (`main.py --N 90 --P 42 --K 43 --temperature 20.8 --humidity 82 --ph 6.5 --rainfall 203`) and Streamlit UI (`app.py`).
  - Three 150-DPI charts saved to `outputs/`:
    1. `feature_correlation_heatmap.png`: $7 \times 7$ Pearson correlation heatmap (`sns.heatmap(..., annot=True, fmt=".2f")`).
    2. `feature_importances.png`: Horizontal bar chart of Gini feature importances.
    3. `confusion_matrix.png`: Annotated $22 \times 22$ test-set confusion matrix across all 22 crop labels.

#### 8.10.3 Technology Stack
| Library / Module | Purpose in Project 10 |
| :--- | :--- |
| `scikit-learn` (`>=1.3.0`) | Primary backend: `train_test_split(..., stratify=y)`, `StandardScaler`, `DecisionTreeClassifier`. |
| `numpy` (`>=1.24.0`) | Confusion matrix construction, macro Precision/Recall/F1 calculation (`_classification_metrics`), and pure-NumPy CART Gini Decision Tree (`NumpyDecisionTreeClassifier`, `stratified_split` in `src/fallback_tree.py`). |
| `pandas`, `matplotlib`, `seaborn` | Data loading, correlation heatmap, feature importance chart, and $22 \times 22$ confusion matrix plot. |
| `streamlit` & `argparse` | Web recommendation UI (`app.py`) and parameterized CLI (`main.py`). |

#### 8.10.4 Directory Structure
```text
projects/10-crop-recommendation-system/
├── README.md                              # Project documentation & metrics
├── app.py                                 # Streamlit 22-class recommendation dashboard
├── data/
│   └── Crop_recommendation.csv            # 2,200 rows × 8 columns (22 crops × 100 rows)
├── main.py                                # CLI with --N, --P, --K, --temperature, --humidity, --ph, --rainfall
├── outputs/
│   ├── confusion_matrix.png               # 22×22 annotated confusion matrix
│   ├── crop_metrics.json                  # Accuracy, Macro Precision/Recall/F1 & Gini importances
│   ├── feature_correlation_heatmap.png    # 7×7 feature correlation heatmap
│   └── feature_importances.png            # Gini feature importance bar chart
├── requirements.txt                       # pandas, numpy, matplotlib, seaborn, scikit-learn, streamlit
├── screenshots/                           # Verified copies of the 3 PNG charts
├── src/
│   ├── __init__.py
│   ├── fallback_tree.py                   # NumpyDecisionTreeClassifier, _Node, NumpyStandardScaler, stratified_split
│   └── model.py                           # CropRecommender, FEATURE_COLS, _classification_metrics
└── tests/
    └── test_model.py                      # 2 unit tests
```

#### 8.10.5 Architecture
```mermaid
flowchart LR
    CSV[("data/Crop_recommendation.csv<br/>(2,200 rows · 22 classes × 100)")] --> STRAT["Stratified 80/20 Split<br/>(1,760 train / 440 test · random_state=42)"]
    STRAT --> SCALE["StandardScaler<br/>fit_transform(X_train)<br/>transform(X_test)"]
    SCALE --> TREE["CART Decision Tree (Gini)<br/>sklearn DecisionTreeClassifier<br/>or NumpyDecisionTreeClassifier"]
    TREE --> CM["_classification_metrics()<br/>22×22 Confusion Matrix<br/>Accuracy (99.32%) · Macro F1 (0.9932)"]
    CM --> OUT["outputs/crop_metrics.json<br/>+ 3 PNG Charts"]
    TREE --> REC["recommend(N, P, K, temp, hum, ph, rain)<br/>Validates pH (0..14) & Humidity (0..100)"]
```

#### 8.10.6 Execution Workflow
1. **Label Encoding & Stratified Split:** `train_and_evaluate()` loads `Crop_recommendation.csv`, sorts the 22 unique crop labels alphabetically (`self.classes_`: `'apple'` through `'watermelon'`), maps labels to integer indices `0..21`, and performs a stratified 80/20 split so every crop has exactly 80 training rows and 20 test rows.
2. **Scaling & Tree Construction:** Fits `StandardScaler` on `X_train`, transforms both `X_train` and `X_test`, and fits the Decision Tree. In `NumpyDecisionTreeClassifier`, `_build()` recursively selects the feature and midpoint threshold maximizing Gini impurity reduction $\Delta G = G_{\text{parent}} - \left(\frac{n_L}{n} G_L + \frac{n_R}{n} G_R\right)$ while accumulating sample-weighted Gini importance `self._raw_importances[feat] += gain * len(y)`.
3. **Evaluation & Inference:** Computes the $22 \times 22$ confusion matrix `cm`, calculates accuracy and macro-averaged precision, recall, and F1, saves the 3 charts and `outputs/crop_metrics.json`, and in `recommend()` validates `ph` and `humidity`, scales the 7-element NumPy vector, predicts the class index, and returns `self.classes_[idx].title()`.

#### 8.10.7 Python Concepts Demonstrated
- **Recursive Tree Construction with `@dataclass` Nodes (`src/fallback_tree.py` lines 29–114):**
  - `_Node` stores `feature_idx`, `threshold`, `left: Optional[_Node]`, `right: Optional[_Node]`, and leaf `prediction: Optional[int]`. `_build()` terminates at pure nodes (`len(classes) == 1`), `depth >= self.max_depth`, `len(y) < self.min_samples_split`, or `gain <= 1e-9`, and `_predict_one()` traverses from `self.root_` to a leaf in $O(\text{depth})$ time.

#### 8.10.8 Important Source-Code Walkthrough
- **projects/10-crop-recommendation-system/src/model.py:**
  - `_classification_metrics(y_true, y_pred, n_classes)` (lines 33–57): Builds `cm[t, p] += 1` and computes per-class `tp`, `fp`, `fn`, precision, recall, and F1 before macro-averaging across all 22 classes.
  - `CropRecommender.recommend(...)` (lines 132–154): Enforces `0 <= ph <= 14` and `0 <= humidity <= 100` before running `self.scaler.transform(arr)` and `self.model.predict(scaled)`.

#### 8.10.9 Database Documentation
Not applicable (uses `data/Crop_recommendation.csv` and outputs `outputs/crop_metrics.json`).

#### 8.10.10 API Documentation
Not applicable (exposes `CropRecommender.recommend()`, CLI flags in `main.py`, and Streamlit `app.py`).

#### 8.10.11 Installation and Execution
```bash
# 1. Headless CLI with default sample inputs (N=25, P=25, K=25, temp=25, hum=90, ph=6.5, rain=250 -> Coconut)
(cd projects/10-crop-recommendation-system && python main.py)

# 2. Headless CLI with custom soil/climate arguments (recommends Rice)
(cd projects/10-crop-recommendation-system && python main.py --N 90 --P 42 --K 43 --temperature 20.8 --humidity 82.0 --ph 6.5 --rainfall 203.0)

# 3. Interactive Streamlit Dashboard
(cd projects/10-crop-recommendation-system && streamlit run app.py)
```

#### 8.10.12 Testing
- **Test File:**  (`TestCropRecommender(unittest.TestCase)`)
- **Verified Test Cases (2/2 Passing in 2.372s on 2026-11-29):**
  1. `test_train_evaluate_and_recommend`: Asserts `rows == 2200`, `num_classes == 22`, `metrics["accuracy"] > 0.90` (`0.9932`), and verifies `recommend(90, 42, 43, 20.8, 82.0, 6.5, 203.0)` returns a non-empty string (`"Rice"`).
  2. `test_invalid_ph_raises`: Asserts `ValueError` when calling `recommend(..., ph=18.0, ...)`.

#### 8.10.13 Security
- **Implemented Controls:** Domain range validation on `ph` (`0..14`) and `humidity` (`0..100`); converted raw NumPy arrays to avoid `StandardScaler` feature-name mismatch warnings.

#### 8.10.14 Limitations and Future Improvements
- **Current Limitations:** A single unpruned Decision Tree (`max_depth=15` in fallback, unlimited in `scikit-learn` default) creates axis-aligned rectangular decision boundaries and returns a single deterministic class label without class probability estimates; negative nutrient values (`N`, `P`, `K`, `rainfall`) are prevented in Streamlit `number_input(min_value=0.0)` but not explicitly rejected in `recommend()`.
- **Proposed Future Enhancements:** Add non-negativity validation for `N`, `P`, `K`, and `rainfall` inside `recommend()`, and add `RandomForestClassifier` with `predict_proba()` top-3 crop confidence rankings.

#### 8.10.15 Learning Outcomes
- Identifying and fixing train/serve preprocessing skew (where a model was trained on unscaled features but queried with scaled features).
- Using stratified train/test splitting and macro-averaged F1 across 22 balanced classes.

#### 8.10.16 Interview Preparation (Project 10)
1. **Q (Beginner): What critical bug existed in the original `ML.ipynb` crop recommendation cells between model training and `crop_recommend()`?**
   - **A:** In `ML.ipynb` Cell 60, `sc = StandardScaler()` was fit on `x_train`, but its return value wasn't assigned back to `x_train` (that assignment was trapped inside raw unexecuted Cell 63). As a result, `DT.fit(x_train, y_train)` in Cell 62 trained the Decision Tree on *raw unscaled* features (like `rainfall = 200 mm`), while `crop_recommend()` in Cell 66 called `sc.transform(features)` and fed *z-score scaled* numbers (like `rainfall = +1.8`) into `DT.predict()`, causing nonsensical predictions. Project 10 fixes this by consistently training and predicting on `StandardScaler`-transformed arrays.
2. **Q (Intermediate): How is Gini impurity defined in a CART Decision Tree?**
   - **A:** For a node containing samples distributed across $C$ classes with empirical proportions $p_1, p_2, \dots, p_C$, Gini impurity is $G = 1 - \sum_{c=1}^{C} p_c^2$. A pure node where all samples belong to one class has $G = 0$, while a uniformly mixed node has maximum impurity $1 - \frac{1}{C}$.

### 8.11 Project 11 — Mall Customer Segmentation



#### 8.11.1 Project Identity
- **Project Number:** `11`
- **Official Project Name:** Mall Customer Segmentation (K-Means)
- **Project Directory:**
- **Historical Origin:** Extracted and engineered from  (Cells 68–78).
- **Purpose:** Segment 200 retail mall customers (`data/Mall_Customers.csv`) across 3 behavioral/demographic features (`Age`, `Annual Income (k$)`, `Spending Score (1-100)`) using standardized **K-Means Clustering** with Elbow inertia and Silhouette Score evaluation across $K = 2\dots11$, quantitative cluster profiling, CSV export, and a dynamic-$K$ Streamlit dashboard (`app.py`).
- **Problem Statement:** In `ML.ipynb` (Cells 77–78), `KMeans(n_clusters=k)` was instantiated without `random_state`, causing cluster assignments and inertia curves to change across runs; evaluation relied solely on visual inspection of the Elbow curve without Silhouette Scores; and cluster labels were not summarized into quantitative segment profiles or exported to CSV.
- **Project Category:** Category C — Machine Learning (Unsupervised Clustering)
- **Application Type:** Streamlit Clustering Dashboard (`app.py`) + Headless CLI Pipeline (`main.py`)
- **Current Implementation Status:** Completed (`v2.0.0`; 1/1 unit test passing).

#### 8.11.2 Features
- **Core Features (Implemented in `src/model.py`, `src/fallback_kmeans.py`, `main.py`, and `app.py`):**
  - Feature selection matching the original notebook: `FEATURE_COLS = ["Age", "Annual Income (k$)", "Spending Score (1-100)"]` (excluding `CustomerID` and `Gender`), standardized via `StandardScaler`.
  - Deterministic K-Means sweep across $K \in \{2, 3, \dots, 11\}$ (`n_init=10, random_state=42`) computing both **Within-Cluster Sum of Squares (Inertia)** and **Euclidean Silhouette Score** for every $K$:
    - Executed metrics at default $K = 5$ (`outputs/segmentation_report.json`): **Inertia = `168.25`**, **Silhouette Score = `0.4166`** (peak Silhouette across $K=2..11$ occurs at $K=6$ with `0.4274`).
  - Dual-backend execution: uses `sklearn.cluster.KMeans` and `sklearn.metrics.silhouette_score` when installed (`backend: "scikit-learn"`) and falls back to `NumpyKMeans` (Lloyd's algorithm with **k-means++** initialization and 10 restarts) and `compute_silhouette_score()` (`backend: "numpy-kmeans-fallback"` in `src/fallback_kmeans.py`).
  - Quantitative cluster profile summaries (`cluster_profiles` in `outputs/segmentation_report.json` at $K=5$, strictly reporting numeric averages without fabricating speculative marketing personas):
    - **Cluster 0:** `39` customers · Avg Age `39.9` · Avg Income `$86.1k` · Avg Spending Score `19.4` (High income, low spending)
    - **Cluster 1:** `20` customers · Avg Age `46.2` · Avg Income `$26.8k` · Avg Spending Score `18.4` (Low income, low spending)
    - **Cluster 2:** `54` customers · Avg Age `25.2` · Avg Income `$41.1k` · Avg Spending Score `62.2` (Younger, moderate-low income, moderate-high spending)
    - **Cluster 3:** `40` customers · Avg Age `32.9` · Avg Income `$86.1k` · Avg Spending Score `81.5` (High income, high spending)
    - **Cluster 4:** `47` customers · Avg Age `55.6` · Avg Income `$54.4k` · Avg Spending Score `48.9` (Older, moderate income, moderate spending)
  - Full labeled dataset export to `outputs/segmented_customers.csv` (200 rows with appended `Cluster` column).
  - Three 150-DPI visualizations saved to `outputs/`:
    1. `elbow_and_silhouette.png`: 2-panel side-by-side plot of Inertia vs. $K$ and Silhouette Score vs. $K$ ($K=2..11$).
    2. `clusters_income_vs_spending.png`: Scatter plot (`sns.scatterplot`) of `Annual Income (k$)` vs. `Spending Score (1-100)` colored by `Cluster`.
    3. `clusters_age_vs_spending.png`: Scatter plot of `Age` vs. `Spending Score (1-100)` colored by `Cluster`.
  - Interactive Streamlit dashboard (`app.py`) with sidebar slider `Number of Clusters (K)` (`2..10`, default `5`) that re-runs segmentation dynamically and offers a `mall_customers_k{K}.csv` download.

#### 8.11.3 Technology Stack
| Library / Module | Purpose in Project 11 |
| :--- | :--- |
| `scikit-learn` (`>=1.3.0`) | Primary backend: `StandardScaler`, `KMeans(n_clusters=k, n_init=10, random_state=42)`, `silhouette_score`. |
| `numpy` (`>=1.24.0`) | Pairwise Euclidean distance matrices (`np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)`), k-means++ probability weighting, Lloyd's iterations, and exact Silhouette Score (`src/fallback_kmeans.py`). |
| `pandas`, `matplotlib`, `seaborn` | Data loading, cluster aggregation, `segmented_customers.csv` export, and 3 diagnostic charts. |
| `streamlit` (`>=1.32.0`) | Interactive dynamic-$K$ clustering dashboard (`app.py`). |

#### 8.11.4 Directory Structure
```text
projects/11-mall-customer-segmentation/
├── README.md                              # Project documentation & clustering metrics
├── app.py                                 # Streamlit interactive clustering dashboard (K=2..10)
├── data/
│   └── Mall_Customers.csv                 # Source dataset (200 rows × 5 columns)
├── main.py                                # Headless K=5 segmentation CLI
├── outputs/
│   ├── clusters_age_vs_spending.png       # Age vs. Spending Score cluster scatter plot
│   ├── clusters_income_vs_spending.png    # Annual Income vs. Spending Score cluster scatter plot
│   ├── elbow_and_silhouette.png           # 2-panel Elbow Inertia & Silhouette Score curve (K=2..11)
│   ├── segmentation_report.json           # Inertia, Silhouette scores, and 5 cluster profiles
│   └── segmented_customers.csv            # 200 customer records with assigned Cluster column
├── requirements.txt                       # pandas, numpy, matplotlib, seaborn, scikit-learn, streamlit
├── screenshots/                           # Verified copies of the 3 PNG charts
├── src/
│   ├── __init__.py
│   ├── fallback_kmeans.py                 # NumpyKMeans (k-means++), NumpyStandardScaler, compute_silhouette_score
│   └── model.py                           # run_segmentation, FEATURE_COLS
└── tests/
    └── test_model.py                      # 1 unit test
```

#### 8.11.5 Architecture
```mermaid
flowchart LR
    CSV[("data/Mall_Customers.csv<br/>(200 rows × 5 cols)")] --> FEAT["Select 3 Numeric Features<br/>Age · Annual Income (k$) · Spending Score (1-100)"]
    FEAT --> SCALE["StandardScaler.fit_transform(X)"]
    SCALE --> SWEEP["Sweep K = 2..11 (n_init=10, random_state=42)<br/>Compute Inertia & Silhouette Score per K"]
    SWEEP --> FINAL["Fit Selected K (Default K=5)<br/>Inertia = 168.25 · Silhouette = 0.4166"]
    FINAL --> PROF["Aggregate Quantitative Cluster Profiles<br/>Count · Avg Age · Avg Income · Avg Spending"]
    PROF --> OUT["outputs/segmentation_report.json<br/>outputs/segmented_customers.csv<br/>3 PNG Charts"]
```

#### 8.11.6 Execution Workflow
1. **Preprocessing:** `run_segmentation()` loads `Mall_Customers.csv`, drops any duplicates/nulls, extracts the 3 numeric columns in `FEATURE_COLS`, and standardizes them to zero mean and unit variance (`X_scaled`).
2. **Hyperparameter Sweep ($K=2..11$):** Calls `fit_kmeans(k)` for each $K \in \{2, \dots, 11\}$ to record `elbow_inertias` and `silhouette_scores`.
3. **Final Clustering & Profiling:** Fits K-Means at `n_clusters` (default `5`), assigns `df["Cluster"] = labels`, computes per-cluster count and mean `Age`, `Annual Income (k$)`, and `Spending Score (1-100)`, writes `outputs/segmented_customers.csv`, saves the 3 PNG charts, and writes `outputs/segmentation_report.json`.

#### 8.11.7 Python Concepts Demonstrated
- **Vectorized 3D Broadcasting for Pairwise Euclidean Distances (`src/fallback_kmeans.py` lines 53, 75):**
  - *Beginner explanation:* Instead of writing slow nested `for` loops in Python to measure the distance between every customer and every cluster center, NumPy reshaping lets C code calculate all distances in one step.
  - *Technical explanation:* `X[:, None, :] - centers[None, :, :]` broadcasts a `(200, 1, 3)` array against a `(1, K, 3)` array to produce a `(200, K, 3)` difference tensor, and `np.linalg.norm(..., axis=2)` collapses the feature axis into a `(200, K)` Euclidean distance matrix.

#### 8.11.8 Important Source-Code Walkthrough
- **projects/11-mall-customer-segmentation/src/fallback_kmeans.py:**
  - `NumpyKMeans._init_plusplus(self, X, rng)` (lines 32–42): Selects the first centroid uniformly at random and each subsequent centroid with probability proportional to squared distance $D(x)^2$ from the closest existing centroid (`probs = dists / total`).
  - `compute_silhouette_score(X, labels)` (lines 72–92): Computes exact mean Intra-Cluster distance $a(i)$, nearest-other-cluster distance $b(i)$, and Silhouette coefficient $s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))}$.

#### 8.11.9 Database Documentation
Not applicable (reads `data/Mall_Customers.csv` and writes `outputs/segmented_customers.csv` and `outputs/segmentation_report.json`).

#### 8.11.10 API Documentation
Not applicable (provides `run_segmentation()`, CLI `main.py`, and Streamlit `app.py`).

#### 8.11.11 Installation and Execution
```bash
# Headless CLI segmentation (K=5)
(cd projects/11-mall-customer-segmentation && python main.py)

# Interactive Streamlit Dashboard (dynamic K slider 2..10)
(cd projects/11-mall-customer-segmentation && streamlit run app.py)
```

#### 8.11.12 Testing
- **Test File:**  (`TestMallSegmentation(unittest.TestCase)`)
- **Verified Test Cases (1/1 Passing in 0.693s on 2026-11-29):**
  1. `test_segmentation_pipeline`: Runs `run_segmentation(..., n_clusters=5)` in a temporary directory, asserting `rows == 200`, `len(cluster_profiles) == 5`, `silhouette_score > 0.30` (`0.4166`), and verifying `segmented_customers.csv` exists.

#### 8.11.13 Security
- **Implemented Controls:** Portable relative paths; read-only source dataset handling.

#### 8.11.14 Limitations and Future Improvements
- **Current Limitations:** `run_segmentation()` calls `fit_kmeans(n_clusters)` once during the $K=2..11$ loop and a second time after the loop; the categorical `Gender` column is excluded from clustering features; 2D scatter plots (`Income vs. Spending` and `Age vs. Spending`) project 3D clusters onto 2D planes, which makes Cluster 2 and Cluster 4 appear partially overlapping in `Income vs. Spending` even though they are cleanly separated along the `Age` axis (`25.2` vs. `55.6` years).
- **Proposed Future Enhancements:** Cache the fitted labels/inertia/silhouette from the $K=2..11$ sweep to avoid refitting `n_clusters`, and add a 3D scatter visualization (`Age`, `Annual Income`, `Spending Score`).

#### 8.11.15 Learning Outcomes
- Combining Elbow inertia curves with Silhouette Scores to evaluate unsupervised clustering quality.
- Implementing k-means++ centroid initialization and Silhouette Score from scratch in NumPy.

#### 8.11.16 Interview Preparation (Project 11)
1. **Q (Beginner): Why must `Age`, `Annual Income (k$)`, and `Spending Score (1-100)` be standardized with `StandardScaler` before running K-Means?**
   - **A:** K-Means assigns points to clusters using Euclidean distance. If features have different numeric ranges (`Annual Income` reaches `137`, `Spending Score` is `1..99`, `Age` is `18..70`), features with larger variances dominate the Euclidean distance calculation. Standardizing all 3 features to unit variance ensures each feature contributes equally to cluster geometry.
2. **Q (Intermediate): How do Inertia and Silhouette Score differ when choosing the optimal number of clusters $K$?**
   - **A:** **Inertia** ($\sum_{i} \|x_i - \mu_{c(i)}\|^2$) measures only within-cluster compactness and decreases monotonically as $K$ increases (reaching 0 when $K = N$), requiring a heuristic "elbow" check. **Silhouette Score** ($s \in [-1, 1]$) compares within-cluster cohesion $a(i)$ against nearest-neighbor cluster separation $b(i)$ via $\frac{b(i) - a(i)}{\max(a(i), b(i))}$, peaking at values of $K$ that balance tight clusters with clear separation between clusters (in Project 11, rising from `0.3355` at $K=2$ to `0.4166` at $K=5$ and `0.4274` at $K=6$).

## 9. Python Concepts and Learning Archive

### 9.1 Structure and Purpose of `learning-archive/`

The  directory preserves the original coursework, exploratory notebooks, scripts, and sample files from which the 11 standalone projects were extracted. As mandated by , `learning-archive/` is **historical reference material**—not a collection of production applications—and is excluded from Ruff linting (`exclude = ["learning-archive", ".venv", "__pycache__"]` in ) so its original cell structure and learning progression remain intact. Only sensitive personal identifiers (phone numbers, local Windows user paths, hardcoded MySQL passwords, and the personal UPI QR code `qr.jpeg`) were sanitized for public GitHub safety.

`learning-archive/` is organized into six subdirectories:
1. : 9 original Jupyter notebooks (`ML.ipynb`, `Oops.ipynb`, `Panda.ipynb`, `Panda (2).ipynb`, `Untitled5.ipynb`, `basic.ipynb`, `basics_python lab 1.ipynb`, `matplotlib.ipynb`, `sql.ipynb`).
2. : 3 original Python script files (`bank.py`, `my2.py`, `my.py`).
3. : 2 sample text files (`data.txt`, `server.txt`) manipulated by the early file-handling exercises.
4. : Original copies of the 5 active CSV datasets (`nba.csv`, `airlines.csv`, `solarpowergeneration.csv`, `Crop_recommendation.csv`, `Mall_Customers.csv`).
5. : Contains  explaining that `qr.jpeg` was removed from the public repository and quarantined in `.gitignore` because it encoded a personal UPI Virtual Payment Address.
6. : 3 cleaned, self-contained reference notebooks (`algorithms_and_oop_exercises_cleaned.ipynb`, `matplotlib_cleaned.ipynb`, `ml_diabetes_experiment_cleaned.ipynb`) that preserve standalone exercises not extracted into the 11 main projects.

### 9.2 Original Notebooks, Scripts, and Exercises Inventory

Every file in `learning-archive/original-*` was inspected at the cell and line level:

| File Path | Type & Size | Contents & Learning Scope | Relationship to Standalone Projects / Cleaned Notebooks |
| :--- | :--- | :--- | :--- |
|  | `.py` (62 lines) | Defines `class Bank` with `self.name`, `self.password`, private `self.__balance`, `self.is_logged_in`, `login()`, `logout()`, `withdraw()`, `deposit()`, and `check_balance()`. Implements a "single action per login" rule (`self.is_logged_in = False` after every action). | Extracted and upgraded into **Project 01** (). |
|  | `.py` (68 lines) | Defines `class FileManager` wrapping a single filename (`self.file`) with `show()`, `write()`, `append()`, `tell()`, `action()`, `delete()`, `ar()`, and `showline()`. *(Note: Line 1 has `git config --global user.name "Akshay Budarapu"` accidentally prepended before `class FileManager:`.)* | Extracted and upgraded into **Project 02** (). |
|  | `.py` (actually `nbformat 4.5` JSON) | A 1-cell Jupyter notebook JSON document containing the exact same `FileManager` class as `my2.py`, saved with a `.py` file extension. | Preserved for historical fidelity; superseded by **Project 02**. |
|  | `.ipynb` (35 cells: 33 code, 2 MD) | **Cells 1–2:** `class Car` (`self.__color=color,`, `self.speed`). **Cells 3–13:** `class bank` interactive tests. **Cells 14–26:** `class User` -> `Rider(User)`, `Driver(User)` ride-sharing hierarchy (`request_ride`, `accept_ride`, `calculate_fare`). **Cells 27–29:** Procedural file I/O functions on `server.txt`. **Cells 30–33:** Iterative Base-13 number converter (`convertToBase13`, `ConvertToBase13new`). | Cells 3–13 $\to$ **Project 01**; Cells 14–26 $\to$ **Project 03**; Cells 27–29 $\to$ **Project 02**; Cells 30–33 $\to$ `algorithms_and_oop_exercises_cleaned.ipynb`. |
|  | `.ipynb` (104 cells: 100 code, 4 MD) | **Cells 1–36:** Strings, lists, tuples, slicing, and methods. **Cells 37–50:** `if/elif/else` conditionals (leap year, vowel check, grading). **Cells 51–62:** `for`/`while` loops (multiplication tables, digit sum/reverse). **Cells 63–64:** **Akshay Restaurant** 20-item ordering, 18% GST, 10% discount, Card/UPI/QR checkout. **Cells 65–66:** ATM 3-attempt PIN loop. **Cells 67–88:** Functions, positional/keyword/default arguments, `*args` (`shopping_cart`), `**kwargs` (`student_marks`, `course_register`), dictionary bank/employee exercises. **Cells 89–99:** `lambda`, `map()`, `filter()` exercises. **Cells 100–102:** File functions on `server.txt`. | Cells 63–64 $\to$ **Project 04**; Cell 66 PIN lockout $\to$ **Project 01**; remaining cells preserved as foundational Python syntax exercises. |
|  | `.ipynb` (23 code cells) | **Cells 0–4, 10–11:** `random.randrange`, dicts, ternary expressions, tuples, sets. **Cells 5–6:** Higher-order function decorators (`@changecase`, `@addgreeting`). **Cells 7–9:** Importing `my2` and `bank as B`. **Cells 13–16:** CLI Number Betting Game (0–9, 10x), CLI Even-Odd Betting Game (2x), and two dark-mode Tkinter GUI versions (`Betting Game`, `Casino Betting`). **Cells 17–22:** Salary bonus `if/elif`, `class company`, `class Person` -> `Employee(Person)`, and `class squre` / `class circle` (`Function_area` polymorphism). | Cells 13–16 $\to$ **Project 05**; decorator and OOP exercises preserved as learning archive material. |
|  | `.ipynb` (18 cells: 17 code, 1 MD) | Connects to local MySQL (`database="a01"`, sanitized password placeholder `os.getenv("DB_PASSWORD", "<YOUR_DB_PASSWORD>")`), runs `ALTER TABLE a01.the`, single `INSERT`, batch `executemany`, `SELECT *`, `UPDATE`, CLI student prompt, and a Tkinter `Student Data Entry` GUI (`save_data()`). | Extracted and upgraded into **Project 06** (). |
|  &  | `.ipynb` (74 cells & 21 cells) | **Cells 1–16:** Pandas `Series` and `DataFrame` creation, custom indices, reindexing. **Cells 17–43:** Loading and inspecting `airlines.csv` (`shape`, `info`, `dtypes`, `astype`, `rename`, `unique`, `value_counts`). **Cells 45–71:** Loading and cleaning `nba.csv` (`loc`, `iloc`, `query("Age>30")`, `isnull().sum()`, `dropna`, mean `Salary` `fillna`, `groupby("College")`). **Cell 72:** Timing benchmark comparing $O(n)$ `linear_search` vs. $O(\log n)$ `binary_search`. (`Panda (2).ipynb` is an earlier 20-cell subset of `Panda.ipynb` Cells 1–18.) | Airlines cells $\to$ **Project 08**; NBA cells $\to$ **Project 07**; Cell 72 search benchmark $\to$ `algorithms_and_oop_exercises_cleaned.ipynb`. |
|  | `.ipynb` (80 cells: 78 code, 1 MD, 1 raw) | Four distinct machine-learning workflows: **(1) Cells 1–31:** Solar power `LinearRegression` on `solarpowergeneration.csv`. **(2) Cells 32–38:** Binary `LogisticRegression` on `sklearn.datasets.load_diabetes()` binarized at median `y`. **(3) Cells 39–67:** 22-class `DecisionTreeClassifier` on `Crop_recommendation.csv` + `crop_recommend()`. **(4) Cells 68–78:** `KMeans` customer clustering ($K=2..11$ elbow plot and $K=5$ scatter plot) on `Mall_Customers.csv`. | Workflow 1 $\to$ **Project 09**; Workflow 2 $\to$ `ml_diabetes_experiment_cleaned.ipynb`; Workflow 3 $\to$ **Project 10**; Workflow 4 $\to$ **Project 11**. |
| [`../learning-archive/original-notebooks/basics_python lab 1.ipynb`](learning-archive/original-notebooks/basics_python lab 1.ipynb) | `.ipynb` (171 cells: 166 code, 4 MD, 1 raw) | **Cells 1–83:** Python lab exercises (strings, slicing, operators, lists, tuples, dicts, `while`/`for` loops, comprehensions, `lambda`, functions, `*student`, `**student`, `math`, `try/except`). **Cells 84–170:** Comprehensive **NumPy Array Lab** covering 1D/2D/3D/4D arrays (`shape`, `ndim`, `dtype`), `ones`, `zeros`, `random.random`, `full`, `identity`, `arange`, `linspace`, multidimensional slicing (`a[:2, 1:, 1:]`), `reshape`, `transpose`, `flatten('F')`, and memory comparison (`sys.getsizeof` vs. `nbytes`). | Independent foundational Python & NumPy laboratory preserved in `learning-archive/original-notebooks/`. |
|  | `.ipynb` (18 code cells) | Matplotlib plotting gallery: basic line plots, sine wave (`np.sin`), `plt.subplot(1, 2, ...)`, marker styles, vertical/horizontal/stacked bar charts (`rice` vs. `wheat`), scatter plots, normal-distribution histogram (`np.random.normal(170, 10, 250)`), pie chart with `explode`, and multi-series `plt.boxplot()`. | Cleaned and organized in . |
|  &  | `.txt` (4 lines & 8 lines) | Scratch text files used by `my2.py`, `Oops.ipynb` Cell 28, and `basic.ipynb` Cell 101 to practice `open()`, `read()`, `readlines()`, `seek()`, `tell()`, and `writelines()`. | Replaced in **Project 02** by `projects/02-cli-file-manager/data/sample_notes.txt` and `outputs/demo_workspace/`. |

### 9.3 Cleaned Reference Notebooks (`cleaned-notebooks/`)

Three standalone notebooks in  preserve important algorithmic, visualization, and machine-learning exercises that were independent of the 11 main projects:

1. ** (5 cells):**
   - **Section 1 — Base-13 Number Converter (from `Oops.ipynb` Cells 30–33):** Defines `convert_to_base13(num: int) -> str` using `digits = '0123456789ABC'`, handling `0`, negative integers (`is_negative = num < 0`), and repeated modulo/floor-division (`num % 13`, `num //= 13`), and tests `[0, 13, 25, -42, 169]` (`0 -> 0`, `13 -> 10`, `25 -> 1C`, `-42 -> -33`, `169 -> 100`).
   - **Section 2 — Linear Search vs. Binary Search Benchmark (from `Panda.ipynb` Cell 72):** Compares $O(n)$ `linear_search(arr, target)` against $O(\log n)$ `binary_search(arr, target)` on a sorted sample of `100,000` integers drawn from `range(500_000)` using high-resolution `time.perf_counter()` timers (replacing the original notebook's `dataset_size = 10_000_000` so the cell completes in milliseconds).
2. ** (7 cells):**
   - Cleans `original-notebooks/matplotlib.ipynb` into three structured sections: (1) Basic Line & Sine Wave Plots (`np.linspace(0, 10, 100)`, `np.sin(x)`), (2) Stacked Bar Chart (`Rice vs. Wheat Export Share` across `2019–2022` using `bottom=rice` and fixing the typo `Prefrence` $\to$ `Preference (%)`), and (3) Car Brand Distribution Pie Chart (`plt.pie(..., autopct='%1.1f%%', startangle=140)`). Also documents the fix for the original notebook's `plt.savefig()` ordering bug (where calling `plt.savefig()` *after* `plt.show()` saved a blank canvas because `plt.show()` clears the current figure).
3. ** (2 cells):**
   - Extracts `original-notebooks/ML.ipynb` Cells 32–38 into a self-contained binary classification notebook using `sklearn.datasets.load_diabetes()`. It binarizes the continuous target at the median (`y_binary = (y > np.median(y)).astype(int)`), performs a stratified 80/20 split (`train_test_split(..., stratify=y_binary)`), scales features with `StandardScaler`, fits `LogisticRegression(random_state=42)`, and prints test accuracy and `classification_report()`.

### 9.4 Traceability Map: Archive to Standalone Projects

```mermaid
flowchart LR
    subgraph Original["learning-archive/ (Original Files)"]
        B_PY["original-scripts/bank.py"]
        M2_PY["original-scripts/my2.py & my.py"]
        OOPS["original-notebooks/Oops.ipynb"]
        BASIC["original-notebooks/basic.ipynb"]
        UNT5["original-notebooks/Untitled5.ipynb"]
        SQL_NB["original-notebooks/sql.ipynb"]
        PANDA["original-notebooks/Panda.ipynb & Panda (2).ipynb"]
        ML_NB["original-notebooks/ML.ipynb"]
        MAT_NB["original-notebooks/matplotlib.ipynb"]
        LAB1["original-notebooks/basics_python lab 1.ipynb"]
    end

    subgraph Extracted["projects/ & cleaned-notebooks/"]
        P01["Project 01: OOP Banking System"]
        P02["Project 02: CLI File Manager"]
        P03["Project 03: Ride-Sharing System"]
        P04["Project 04: Restaurant POS & Billing"]
        P05["Project 05: Even-Odd & Number Arcade"]
        P06["Project 06: Student Information Portal"]
        P07["Project 07: NBA Player Analysis"]
        P08["Project 08: Airline Flight Delay Analysis"]
        P09["Project 09: Solar Power Prediction"]
        P10["Project 10: Crop Recommendation"]
        P11["Project 11: Mall Customer Segmentation"]
        C_ALG["cleaned-notebooks/algorithms_and_oop_exercises_cleaned.ipynb"]
        C_MAT["cleaned-notebooks/matplotlib_cleaned.ipynb"]
        C_DIA["cleaned-notebooks/ml_diabetes_experiment_cleaned.ipynb"]
    end

    B_PY --> P01
    OOPS -->|"Cells 3–13 (bank)"| P01
    BASIC -->|"Cell 66 (3-attempt lockout)"| P01
    M2_PY --> P02
    OOPS -->|"Cells 27–29 (file ops)"| P02
    OOPS -->|"Cells 14–26 (User/Rider/Driver)"| P03
    OOPS -->|"Cells 30–33 (Base-13)"| C_ALG
    BASIC -->|"Cells 63–64 (Akshay Restaurant)"| P04
    UNT5 -->|"Cells 13–16 (Betting CLI & Tkinter)"| P05
    SQL_NB -->|"Cells 1–17 (MySQL + Tkinter)"| P06
    PANDA -->|"Cells 19–20, 30, 45–71 (nba.csv)"| P07
    PANDA -->|"Cells 17–43 (airlines.csv)"| P08
    PANDA -->|"Cell 72 (Linear vs Binary Search)"| C_ALG
    ML_NB -->|"Cells 1–31 (Solar Regression)"| P09
    ML_NB -->|"Cells 32–38 (Diabetes Logistic)"| C_DIA
    ML_NB -->|"Cells 39–67 (Crop Decision Tree)"| P10
    ML_NB -->|"Cells 68–78 (Mall K-Means)"| P11
    MAT_NB --> C_MAT
```

### 9.5 Repository-Wide Python Concepts Catalog (26 Concepts)

Every concept below is explained at both a **Beginner** level (plain language and practical purpose) and a **Technical** level (exact file path, real repository code example, line-by-line explanation, and contribution to the learning journey).

#### 1. Variables and Data Types
- **Beginner Explanation & Purpose:** Variables store named values in memory, and data types (`int`, `float`, `str`, `bool`, `Decimal`) determine what operations are valid and how numbers or text are represented.
- **Where It Appears:** Introduced in `basics_python lab 1.ipynb` (Cells 2–7: `a = 7`, `b = "roll"`, `type(a)`); upgraded to strict type annotations and `decimal.Decimal` in  and .
- **Real Code Example (`projects/01-oop-banking-system/src/bank.py` lines 22–26, 41–47):**
  ```python
  TWO_PLACES = Decimal("0.01")
  ACCOUNT_INTEREST_RATES: Dict[str, Decimal] = {
      "SAVINGS": Decimal("0.045"),   # 4.5% APY
      "CHECKING": Decimal("0.005"),  # 0.5% APY
  }

  def to_money(value: int | float | str | Decimal) -> Decimal:
      dec = Decimal(str(value)).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
      return dec
  ```
- **Technical Walkthrough & Learning Contribution:** Shows the transition from dynamic untyped variables in lab notebooks to Python 3.10+ union type annotations (`int | float | str | Decimal`) and exact fixed-point `Decimal` types in financial applications (Projects 01 and 04).

#### 2. Operators
- **Beginner Explanation & Purpose:** Operators perform arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), comparisons (`==`, `!=`, `<`, `<=`, `>`, `>=`), logical combinations (`and`, `or`, `not`), and matrix multiplication (`@`).
- **Where It Appears:** Arithmetic modulo/floor-division (`%`, `//`) in `algorithms_and_oop_exercises_cleaned.ipynb` (`convert_to_base13`) and `projects/05-even-odd-number-betting-game/src/engine.py`; matrix multiplication (`@`) in .
- **Real Code Example (`projects/09-solar-power-generation-prediction/src/fallback_ols.py` lines 53–58):**
  ```python
  A = X.T @ X + self.alpha * np.eye(n_features)
  self.coef_ = np.linalg.solve(A, X.T @ y_centered)
  ```
- **Technical Walkthrough & Learning Contribution:** In `convert_to_base13()`, `num % 13` extracts the least-significant base-13 digit and `num //= 13` shifts the integer right. In `fallback_ols.py`, Python's infix matrix multiplication operator `@` (PEP 465) computes the Gram matrix $X^T X$ and projection $X^T y_{\text{centered}}$ for Ridge regression.

#### 3. Conditional Statements
- **Beginner Explanation & Purpose:** `if`, `elif`, and `else` statements branch execution flow based on boolean conditions, while conditional (ternary) expressions (`x if cond else y`) select a value inline.
- **Where It Appears:** Practiced in `basic.ipynb` (Cells 37–50) and `Untitled5.ipynb` (Cell 2 ternary expression); applied in  for multi-mode game dispatch and  for SQLite/MySQL SQL dialect switching.
- **Real Code Example (`projects/05-even-odd-number-betting-game/src/engine.py` lines 115–136):**
  ```python
  if m == "even_odd":
      sys_num = self._rng.randrange(0, 1000)
      won = (sys_num % 2 == 0 and c == "even") or (sys_num % 2 != 0 and c == "odd")
      net = bet * 2 if won else -bet
  elif m == "number_0_9":
      ...
  elif m == "high_low":
      ...
  else:
      raise ValueError("Mode must be 'even_odd', 'number_0_9', or 'high_low'.")
  ```
- **Technical Walkthrough & Learning Contribution:** Combines multi-branch `if/elif/else` mode routing, compound boolean parity checks (`sys_num % 2 == 0 and c == "even"`), inline ternary payout calculation (`bet * 2 if won else -bet`), and defensive `else: raise ValueError(...)` guards.

#### 4. Loops (`for` and `while`)
- **Beginner Explanation & Purpose:** `for` loops iterate over a known sequence or iterable, whereas `while` loops repeat until a state condition changes (such as dividing a number down to zero or traversing a tree from root to leaf).
- **Where It Appears:** Practiced in `basic.ipynb` (Cells 51–66); applied in  (both `for` loops over features/thresholds and a `while` loop for tree traversal) and .
- **Real Code Example (`projects/10-crop-recommendation-system/src/fallback_tree.py` lines 106–113):**
  ```python
  def _predict_one(self, row: np.ndarray) -> int:
      node = self.root_
      while node is not None and node.prediction is None:
          if row[node.feature_idx] <= node.threshold:
              node = node.left
          else:
              node = node.right
      return int(node.prediction)
  ```
- **Technical Walkthrough & Learning Contribution:** Demonstrates choosing a `while` loop when iteration depth is data-dependent (traversing a binary decision tree until reaching a leaf node where `node.prediction is not None`).

#### 5. Functions
- **Beginner Explanation & Purpose:** Functions (`def`) package reusable logic behind a named interface so code is not copy-pasted across scripts or user interfaces.
- **Where It Appears:** Practiced in `basics_python lab 1.ipynb` (Cells 65–82) and `basic.ipynb` (Cells 67–88); modularized across all 11 projects (e.g., `to_money()`, `categorize_extension()`, `mask_phone()`, `estimate_fare()`, `build_upi_uri()`, `validate_student()`, `clean_nba_data()`, `compute_summary()`).
- **Real Code Example (`projects/03-ride-sharing-oop-system/src/ride_sharing.py` lines 40–46):**
  ```python
  def estimate_fare(distance_km: float, vehicle_type: str = "SEDAN") -> float:
      if distance_km <= 0:
          raise ValueError("Distance must be greater than zero.")
      vtype = vehicle_type.strip().upper()
      if vtype not in VEHICLE_RATES:
          raise ValueError(f"Vehicle type must be one of {list(VEHICLE_RATES)}.")
      return round(BASE_FARE + distance_km * VEHICLE_RATES[vtype], 2)
  ```
- **Technical Walkthrough & Learning Contribution:** Pure helper functions like `estimate_fare()` are called by `RidePlatform.request_ride()`, exposed directly via FastAPI `GET /api/estimate`, and tested independently in `test_ride_sharing.py`.

#### 6. Arguments and Return Values (Positional, Keyword, Default, `*args`, `**kwargs`, Tuple Unpacking)
- **Beginner Explanation & Purpose:** Python functions can accept required positional parameters, optional parameters with default values, variable positional arguments (`*args`), variable keyword arguments (`**kwargs`), and can return multiple values packed as a tuple.
- **Where It Appears:** Explicitly practiced in `basic.ipynb` Cells 81–88 (`order_food`, `book_ticket`, `calculate_salary`, `shopping_cart(*prices)`, `student_marks(**subjects)`) and `basics_python lab 1.ipynb` Cells 72–73; tuple-unpacking return values used in Projects 01 (`_verify_password() -> tuple[bool, bool]`, `transfer() -> tuple[AccountRecord, AccountRecord]`), 07 (`clean_nba_data() -> tuple[pd.DataFrame, Dict]`), 09, and 10.
- **Real Code Example (`learning-archive/original-notebooks/basic.ipynb` Cell 85 & `projects/01-oop-banking-system/src/bank.py` lines 199–201):**
  ```python
  # 1. Arbitrary keyword arguments (**kwargs) in basic.ipynb Cell 85:
  def student_marks(**subjects):
      total = sum(subjects.values())
      ...

  # 2. Multi-value tuple return & unpacking in projects/01-oop-banking-system/src/bank.py:
  is_valid, needs_rehash = self._verify_password(password, row["salt"], row["password_hash"])
  ```
- **Technical Walkthrough & Learning Contribution:** Also used in every context manager's `def __exit__(self, *args) -> None:` across Projects 01, 03, 04, 05, and 06 to accept the 3 exception-info arguments (`exc_type`, `exc_val`, `exc_tb`) cleanly.

#### 7. Lists, Tuples, Sets, and Dictionaries
- **Beginner Explanation & Purpose:** Python's four core collection types serve distinct needs: `list` for ordered mutable sequences, `tuple` for fixed immutable records (such as SQL parameter bindings), `set` for $O(1)$ membership testing and deduplication, and `dict` for key-value lookups.
- **Where It Appears:** All four appear together in  (`CATEGORIES: Dict[str, Set[str]]`),  (`VALID_TRANSITIONS: Dict[str, Set[str]]`), and  (`INITIAL_MENU: List[Tuple[str, str, str, int]]`, `VALID_PAYMENT_METHODS: Tuple[str, ...]`).
- **Real Code Example (`projects/02-cli-file-manager/src/file_manager.py` lines 20–26 & `scripts/security_scan.py` line 21):**
  ```python
  CATEGORIES = {
      "Code": {".py", ".js", ".ts", ".html", ".css", ".sql", ".sh"},
      "Data": {".csv", ".json", ".xml", ".yaml", ".yml", ".db", ".sqlite"},
      ...
  }
  SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".ipynb_checkpoints", ".pytest_cache"}
  ```
- **Technical Walkthrough & Learning Contribution:** Using `set` literals (`{".py", ".js", ...}`) inside `CATEGORIES` and `SKIP_DIRS` ensures `ext in exts` and `part in SKIP_DIRS` execute in $O(1)$ hash-table time rather than $O(n)$ linear scan.

#### 8. Strings and String Operations
- **Beginner Explanation & Purpose:** String methods (`.strip()`, `.lower()`, `.upper()`, `.startswith()`, `.split()`, `.replace()`, `.join()`) and f-strings (`f"{val:>12.2f}"`) clean user inputs and format aligned human-readable tables and receipts.
- **Where It Appears:** Practiced in `basic.ipynb` Cells 1–10 and `basics_python lab 1.ipynb` Cells 5–19; applied in `BankingService.format_statement()` (Project 01), `mask_phone()` (Project 03), `mask_card_number()` and `format_receipt()` (Project 04), and `StudentDatabase.generate_pdf_report()` (Project 06).
- **Real Code Example (`projects/01-oop-banking-system/src/bank.py` lines 387–396):**
  ```python
  lines = [
      f"ACCOUNT STATEMENT — {acc.account_number}",
      f"Holder: {acc.holder_name} ({acc.email}) | Type: {acc.account_type} | APY: {acc.interest_rate*100:.1f}%",
      f"Current Balance: Rs. {acc.balance:,.2f}",
      "-" * 74,
      f"{'Date':<20} {'Type':<16} {'Amount':>12} {'Balance':>12}  Note",
      "-" * 74,
  ]
  for t in txs:
      lines.append(f"{t.created_at:<20} {t.tx_type:<16} {t.amount:>12.2f} {t.balance_after:>12.2f}  {t.note}")
  return "\n".join(lines)
  ```
- **Technical Walkthrough & Learning Contribution:** Uses f-string format specifiers (`:<20` left-aligned 20 chars, `:>12.2f` right-aligned fixed-point 2 decimals, `:,.2f` thousands-separated currency) and `"\n".join(lines)` to build a multi-line statement in $O(n)$ time without repeated string concatenation copies.

#### 9. File Handling
- **Beginner Explanation & Purpose:** File handling reads and writes persistent data on disk using context managers (`with open(...) as fh:`) or `pathlib.Path` methods (`read_text()`, `write_text()`, `read_bytes()`, `write_bytes()`) so file descriptors are never leaked.
- **Where It Appears:** Early `open(..., "r+")` / `seek()` / `tell()` exercises in `my2.py` and `Oops.ipynb` Cell 27; modernized using `pathlib.Path` in **Project 02** ().
- **Real Code Example (`projects/02-cli-file-manager/src/file_manager.py` lines 66–70, 107–113):**
  ```python
  with self.log_path.open("a", encoding="utf-8") as fh:
      fh.write(json.dumps(entry) + "\n")
  ...
  target.parent.mkdir(parents=True, exist_ok=True)
  target.write_text(content, encoding="utf-8")
  ```
- **Technical Walkthrough & Learning Contribution:** Explicitly specifies `encoding="utf-8"` on all text reads and writes so file operations behave identically on Windows (where the default locale encoding can be `cp1252`) and Linux/macOS (`UTF-8`).

#### 10. Exception Handling
- **Beginner Explanation & Purpose:** `try / except / finally` blocks and `raise ... from exc` statements catch anticipated runtime errors, ensure resources (like database cursors) are cleaned up, and surface clear error messages to users or API callers.
- **Where It Appears:** Practiced in `basics_python lab 1.ipynb` Cells 81–83 (`ZeroDivisionError`); applied across all 11 projects (e.g., exception chaining in `to_money()`, `try ... finally: cur.close()` in `StudentDatabase.insert_student()`, `ImportError` fallback handling in Projects 06, 09, 10, 11, and FastAPI `HTTPException` translation in `web_app.py`).
- **Real Code Example (`projects/06-student-database-manager/src/database.py` lines 135–147):**
  ```python
  cur = self._conn.cursor()
  try:
      cur.execute(
          f"INSERT INTO students (id, name, city, phone, email) VALUES ({p},{p},{p},{p},{p})",
          (student.student_id, student.name.strip(), student.city.strip(), student.phone.strip(), student.email.strip().lower()),
      )
      self._conn.commit()
  except Exception as exc:
      raise ValueError(f"Could not insert student (possible duplicate ID or email): {exc}") from exc
  finally:
      cur.close()
  ```
- **Technical Walkthrough & Learning Contribution:** `raise ValueError(...) from exc` preserves the underlying `sqlite3.IntegrityError` or `mysql.connector.IntegrityError` on `__cause__` while presenting a uniform `ValueError` contract to CLI and FastAPI callers, and `finally: cur.close()` guarantees cursor release whether the `INSERT` succeeds or fails.

#### 11. Modules and Imports
- **Beginner Explanation & Purpose:** Splitting code across modules (`src/bank.py`, `main.py`, `web_app.py`, `tests/test_bank.py`) separates reusable domain logic from entry points and tests.
- **Where It Appears:** Early module imports practiced in `Untitled5.ipynb` Cells 7–8 (`import my2`, `import bank as B`); structured package imports (`from src.bank import BankingService`), conditional feature detection (`importlib.util.find_spec("pytest")` in `scripts/run_all_tests.py`), and deferred lazy imports (`import tkinter as tk` inside `launch_gui()`) across Projects 01–11.
- **Real Code Example (`scripts/run_all_tests.py` lines 15–16):**
  ```python
  use_pytest = importlib.util.find_spec("pytest") is not None
  runner = "pytest" if use_pytest else "unittest"
  ```
- **Technical Walkthrough & Learning Contribution:** `importlib.util.find_spec()` probes whether a third-party package is installed without importing it, enabling zero-crash environment adaptation.

#### 12. Object-Oriented Programming (OOP) Design
- **Beginner Explanation & Purpose:** OOP bundles state (such as a database connection, configuration parameters, or trained ML weights) and behavior (methods that query or mutate that state) into cohesive objects with clear responsibilities.
- **Where It Appears:** Across all stateful services (`BankingService`, `WorkspaceFileManager`, `RidePlatform`, `RestaurantPOS`, `GameService`, `StudentDatabase`) and ML estimators (`SolarPowerPredictor`, `CropRecommender`, `NumpyStandardScaler`, `NumpyLinearRegression`, `NumpyRidgeRegression`, `NumpyDecisionTreeClassifier`, `NumpyKMeans`).
- **Technical Walkthrough & Learning Contribution:** In Projects 09 and 10, `SolarPowerPredictor` and `CropRecommender` follow the estimator stateful pattern: `train_and_evaluate()` populates `self.scaler`, `self.model`, and `self.feature_names` / `self.classes_`, which `predict()` / `recommend()` subsequently use for inference.

#### 13. Classes and Objects
- **Beginner Explanation & Purpose:** A `class` is a blueprint defining attributes and methods; an object (instance) is a concrete realization created by calling the class. Multiple instances of the same class maintain independent state.
- **Where It Appears:** Every project's `test_*.py` instantiates an isolated service object in `setUp()` (`self.svc = BankingService(":memory:")`), while `web_app.py` instantiates a file-backed service object (`service = BankingService(DB_PATH)`).
- **Real Code Example (`projects/01-oop-banking-system/tests/test_bank.py` lines 15–18):**
  ```python
  def setUp(self) -> None:
      self.svc = BankingService(":memory:")
      self.a1 = self.svc.create_account("Aarav", "aarav@example.com", "pass1234", "SAVINGS", "1000.00")
      self.a2 = self.svc.create_account("Priya", "priya@example.com", "pass5678", "CHECKING", "500.00")
  ```
- **Technical Walkthrough & Learning Contribution:** Here `self.svc` is an instance of `BankingService`, and `self.a1` and `self.a2` are two distinct instances of the `AccountRecord` class.

#### 14. Constructors (`__init__`)
- **Beginner Explanation & Purpose:** The `__init__` method runs automatically when a new object is created, initializing its attributes, validating configuration, and setting up required resources (such as opening a database connection or creating a workspace directory).
- **Where It Appears:** Implemented in every service and estimator class across Projects 01–06 and 09–11.
- **Real Code Example (`projects/02-cli-file-manager/src/file_manager.py` lines 48–51):**
  ```python
  def __init__(self, root_dir: str | Path, log_path: Optional[str | Path] = None) -> None:
      self.root = Path(root_dir).resolve()
      self.root.mkdir(parents=True, exist_ok=True)
      self.log_path = Path(log_path).resolve() if log_path else None
  ```
- **Technical Walkthrough & Learning Contribution:** Normalizes string or `Path` inputs to canonical resolved `Path` objects once at construction time so every downstream method can rely on `self.root` being an existing, absolute directory.

#### 15. Inheritance
- **Beginner Explanation & Purpose:** Inheritance (`class Child(Parent):`) allows a subclass to reuse and specialize the attributes and methods of a base class.
- **Where It Appears:**
  1. Domain class hierarchies in `learning-archive/original-notebooks/Oops.ipynb` Cell 14 (`class Rider(User)` and `class Driver(User)` calling `super().__init__(name, phone)`) and `Untitled5.ipynb` Cell 18 (`class Employee(Person)` calling `super().__init__(name, age)`).
  2. Custom exception classes in  (`AuthenticationError(PermissionError)`, `AccountLockedError(PermissionError)`, `InsufficientFundsError(ValueError)`).
  3. Pydantic request models inheriting from `pydantic.BaseModel` (`CreateAccountRequest(BaseModel)`, `BookRideRequest(BaseModel)`, `PlaceOrderRequest(BaseModel)`, `PlayRequest(BaseModel)`, `AddStudentRequest(BaseModel)`).
  4. All 11 test suites inheriting from `unittest.TestCase` (`class TestBankingService(unittest.TestCase)`).
- **Real Code Example (`learning-archive/original-notebooks/Oops.ipynb` Cell 14 & `projects/01-oop-banking-system/src/bank.py` lines 29–39):**
  ```python
  # 1. Domain inheritance with super().__init__() in Oops.ipynb Cell 14:
  class Driver(User):
      def __init__(self, name, phone, car, location):
          super().__init__(name, phone)
          self.car = car
          self.location = location
          self.__available = True

  # 2. Exception inheritance in projects/01-oop-banking-system/src/bank.py:
  class AuthenticationError(PermissionError):
      """Raised on invalid credentials or unauthenticated access."""
  ```

#### 16. Encapsulation
- **Beginner Explanation & Purpose:** Encapsulation hides internal representation details and protects sensitive state (such as account balances, database connections, or password hashes) so external callers must use validated methods rather than mutating internal fields directly.
- **Where It Appears:**
  - Double-underscore name mangling (`self.__balance` in `learning-archive/original-scripts/bank.py`; `self.__phone` and `self.__available` in `Oops.ipynb` Cell 14).
  - Single-underscore private attributes and helper methods (`self._conn`, `self._rng`, `self._placeholder`, `_init_schema()`, `_hash_password()`, `_verify_password()`, `_record_tx()`, `_safe_path()`, `_log()`) paired with `@dataclass(frozen=True)` immutable return records across Projects 01–06.
- **Real Code Example (`projects/01-oop-banking-system/src/bank.py` lines 50–59):**
  ```python
  @dataclass(frozen=True)
  class AccountRecord:
      account_number: str
      holder_name: str
      email: str
      account_type: str
      balance: Decimal
      interest_rate: Decimal
      is_locked: bool
      created_at: str
  ```
- **Technical Walkthrough & Learning Contribution:** Attempting to mutate `acc.balance = Decimal("999999.00")` on an `AccountRecord` raises `dataclasses.FrozenInstanceError`, forcing all balance changes through `BankingService.deposit()`, `withdraw()`, or `transfer()`.

#### 17. Polymorphism
- **Beginner Explanation & Purpose:** Polymorphism allows different classes to implement the same method signatures (`fit()`, `predict()`, `fit_transform()`, `transform()`, `execute()`) so calling code can swap one implementation for another without changing its own logic.
- **Where It Appears:**
  1. Introductory duck-typed polymorphism in `learning-archive/original-notebooks/Untitled5.ipynb` Cell 18 (`squre.Function_area(side)` and `circle.Function_area(r)`).
  2. **Estimator & Scaler Duck-Typed Polymorphism in Projects 09, 10, and 11:** `SolarPowerPredictor` (`projects/09/src/model.py`), `CropRecommender` (`projects/10/src/model.py`), and `run_segmentation()` (`projects/11/src/model.py`) treat `sklearn.preprocessing.StandardScaler` and `NumpyStandardScaler`—as well as `sklearn.linear_model.LinearRegression` / `NumpyLinearRegression`, `sklearn.tree.DecisionTreeClassifier` / `NumpyDecisionTreeClassifier`, and `sklearn.cluster.KMeans` / `NumpyKMeans`—interchangeably because the fallback classes implement the exact same `.fit()`, `.transform()`, `.fit_transform()`, `.predict()`, `.coef_`, `.feature_importances_`, `.labels_`, and `.inertia_` interface.
  3. **DB-API 2.0 Connection/Cursor Polymorphism in Project 06:** `StudentDatabase` calls `self._conn.cursor()`, `cur.execute()`, `cur.fetchall()`, and `self._conn.commit()` identically regardless of whether `self._conn` is a `sqlite3.Connection` or a `mysql.connector.MySQLConnection`.
- **Real Code Example (`projects/09-solar-power-generation-prediction/src/model.py` lines 88–96):**
  ```python
  for name, est in candidates.items():
      est.fit(X_train_s, y_train)
      comparison[name] = {
          "train": _regression_metrics(y_train, est.predict(X_train_s)),
          "test": _regression_metrics(y_test, est.predict(X_test_s)),
      }
  ```
- **Technical Walkthrough & Learning Contribution:** The training loop calls `est.fit()` and `est.predict()` polymorphically across `LinearRegression`, `Ridge`, `RandomForestRegressor`, `NumpyLinearRegression`, and `NumpyRidgeRegression`.

#### 18. Abstraction
- **Beginner Explanation & Purpose:** Abstraction hides low-level implementation complexity (such as SQL dialect differences, PBKDF2 byte conversions, or ReportLab PDF canvas coordinates) behind high-level domain methods (`db.generate_pdf_report()`, `svc.transfer()`, `rec.recommend()`).
- **Where It Appears:** Across all service and pipeline facades (`BankingService`, `WorkspaceFileManager`, `RidePlatform`, `RestaurantPOS`, `GameService`, `StudentDatabase`, `SolarPowerPredictor`, `CropRecommender`).
- **Technical Walkthrough & Learning Contribution:** Neither `main.py` nor `web_app.py` ever writes raw SQL queries or computes SHA-256 hashes; they call high-level domain methods on the service layer.

#### 19. Decorators
- **Beginner Explanation & Purpose:** A decorator (`@decorator`) wraps a function or class to add behavior—such as registering an HTTP route, caching expensive data loads, generating boilerplate class methods, or binding a method to a class—without cluttering the function body.
- **Where It Appears:**
  1. Custom closure decorators authored from scratch in `learning-archive/original-notebooks/Untitled5.ipynb` Cells 5–6 (`@changecase` and stacked `@changecase` + `@addgreeting`).
  2. `@dataclass(frozen=True)` and `@dataclass` across Projects 01, 02, 03, 04, 05, 06, and 10.
  3. `@classmethod` (`_hash_password`, `_verify_password`) and `@staticmethod` (`_generate_charts`, `_gini`) in Projects 01, 09, and 10.
  4. FastAPI route decorators (`@app.get(...)`, `@app.post(...)`) in `web_app.py` across Projects 01–06.
  5. Streamlit caching decorators (`@st.cache_data` in Projects 07 & 08; `@st.cache_resource` in Projects 09 & 10).
- **Real Code Example (`learning-archive/original-notebooks/Untitled5.ipynb` Cell 5 & `projects/09-solar-power-generation-prediction/app.py` lines 16–20):**
  ```python
  # 1. Custom stacked decorators in Untitled5.ipynb Cell 5:
  @changecase
  @addgreeting
  def myfunction():
      return "Tobias"  # Output: "HELLO TOBIAS HAVE A GOOD DAY!"

  # 2. Streamlit resource caching decorator in projects/09/app.py:
  @st.cache_resource
  def load_trained():
      predictor = SolarPowerPredictor(random_state=42, test_size=0.2)
      report, df = predictor.train_and_evaluate(BASE / "data" / "solarpowergeneration.csv", BASE / "outputs")
      return predictor, report, df
  ```

#### 20. Iteration and Comprehensions (List, Dict, Set, and Generator Expressions)
- **Beginner Explanation & Purpose:** Comprehensions and generator expressions provide a concise, readable way to transform or filter sequences in a single expression.
- **Where It Appears:** Used extensively in every project:
  - Generator expressions inside `sum()`: `sum((a.balance for a in accounts), Decimal("0.00"))` and `sum(1 for a in accounts if a.is_locked)` (`projects/01/src/bank.py` lines 401–406).
  - Dictionary comprehensions: `{h: paths for h, paths in by_hash.items() if len(paths) > 1}` (`projects/02/src/file_manager.py` line 148) and `{label: int(df[col].sum()) for label, col in DELAY_CAUSE_COLS.items()}` (`projects/08/src/analysis.py` line 44).
  - Set comprehensions: `{item.decode("utf-8") for item in tracked_result.stdout.split(b"\0") if item}` (`scripts/security_scan.py` lines 88–92).
  - Strict parallel iteration with `zip(..., strict=True)` (`projects/09/src/model.py` line 101; `projects/10/src/model.py` lines 35, 99; `projects/11/src/model.py` lines 142–143).

#### 21. Working with CSV Files
- **Beginner Explanation & Purpose:** CSV (Comma-Separated Values) files store tabular data in plain text. Python provides both the standard library `csv` module (for lightweight row-by-row streaming or in-memory string formatting) and `pandas.read_csv()` / `to_csv()` (for vectorized analytical pipelines).
- **Where It Appears:**
  - Standard library `csv.DictWriter` and `csv.DictReader` over `io.StringIO` buffers in **Project 06** ( lines 238–252).
  - `pd.read_csv()` and `df.to_csv(index=False)` across **Projects 07, 08, 09, 10, and 11**.
- **Real Code Example (`projects/06-student-database-manager/src/database.py` lines 238–244):**
  ```python
  def export_csv(self) -> str:
      buf = io.StringIO()
      writer = csv.DictWriter(buf, fieldnames=["student_id", "name", "city", "phone", "email", "avg_score", "attendance_pct"])
      writer.writeheader()
      for row in self.list_students():
          writer.writerow(row)
      return buf.getvalue()
  ```

#### 22. Working with JSON and JSON Lines (`.jsonl`)
- **Beginner Explanation & Purpose:** JSON (`json.dumps()`, `json.loads()`) is the standard format for REST API payloads, structured metric reports, and semi-structured database fields.
- **Where It Appears:**
  1. Append-only JSON Lines (`operations.jsonl`) logging and parsing in **Project 02** (`src/file_manager.py` lines 66–70, 200–204).
  2. Embedded JSON columns in SQLite (`orders.items_json` in **Project 04**; `players.achievements_json` in **Project 05**).
  3. Formatted JSON summary reports (`nba_summary.json`, `airlines_summary.json`, `solar_metrics.json`, `crop_metrics.json`, `segmentation_report.json`) in **Projects 07–11**.
  4. Jupyter `.ipynb` JSON AST parsing in  (`scan_notebook()` lines 58–74).

#### 23. Database Connectivity
- **Beginner Explanation & Purpose:** Database connectivity links Python applications to relational database engines (`sqlite3` and `mysql.connector`) to execute DDL schema creation, transactional DML mutations (`INSERT`, `UPDATE`, `DELETE`), and analytical `SELECT` queries.
- **Where It Appears:** Implemented in **Projects 01, 03, 04, 05, and 06** (see Section 12 for full repository-wide database architecture).

#### 24. Data Analysis
- **Beginner Explanation & Purpose:** Exploratory Data Analysis (EDA) audits dataset dimensions, missing values, duplicates, distributions, and group-level aggregates to turn raw tables into verified statistical summaries.
- **Where It Appears:** Implemented in **Project 07** (`projects/07-nba-player-data-analysis/src/analysis.py`) and **Project 08** (`projects/08-airline-flight-delay-analysis/src/analysis.py`), as well as the EDA stages of **Projects 09, 10, and 11**.

#### 25. Data Visualization
- **Beginner Explanation & Purpose:** Data visualization translates numeric distributions, correlations, model residuals, and cluster boundaries into clear visual charts using Matplotlib and Seaborn.
- **Where It Appears:** Cleaned chart gallery in `learning-archive/cleaned-notebooks/matplotlib_cleaned.ipynb` and automated 150-DPI chart pipelines (`matplotlib.use("Agg")`, `sns.barplot`, `sns.boxplot`, `sns.histplot`, `sns.heatmap`, `sns.scatterplot`) across **Projects 07, 08, 09, 10, and 11** (producing 15 verified charts).

#### 26. Machine Learning
- **Beginner Explanation & Purpose:** Machine learning learns patterns from data: **supervised regression** predicts a continuous number (Project 09 solar kW), **supervised classification** predicts a discrete category label (Project 10 22 crops, plus archived diabetes binary logistic regression), and **unsupervised clustering** discovers natural groupings in unlabeled data (Project 11 K-Means customer segments).
- **Where It Appears:** Implemented in **Projects 09, 10, and 11** (plus `ml_diabetes_experiment_cleaned.ipynb`) with both `scikit-learn` pipelines and pure-NumPy mathematical implementations.

## 10. Dataset Documentation

All 7 CSV datasets present in the repository were programmatically audited for exact row counts, column counts, data types, missing values, and duplicate rows.

### 10.1 Active Project Datasets (Projects 07–11)

Each active dataset exists both in its project's `data/` folder and as an untouched archival copy in :

| Project & Dataset Path | Rows $\times$ Cols | Missing Cells | Duplicates | Column Schema & Data Types | Data Quality & Preprocessing Observations |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Project 07:**  | $458 \times 9$ (457 valid) | **104** (`Name`: 1, `Team`: 1, `Number`: 1, `Position`: 1, `Age`: 1, `Height`: 1, `Weight`: 1, `College`: 85, `Salary`: 12) | 0 | `Name` (`object`), `Team` (`object`), `Number` (`float64`), `Position` (`object`), `Age` (`float64`), `Height` (`object`), `Weight` (`float64`), `College` (`object`), `Salary` (`float64`) | Final row (row 458) is completely blank (9 `NaN`s). Dropping all-null rows leaves 457 players with 84 missing `College` values (filled with `"Not Listed"`) and 11 missing `Salary` values (imputed with mean `$4,842,684.11`). |
| **Project 08:**  | $4,408 \times 24$ | **0** | 0 | `Airport.Code` (`object`, renamed to `Airport_Code`), `Airport.Name` (`object`), `Time.Label` (`object`), `Time.Month` (`int64`), `Time.Month Name` (`object`), `Time.Year` (`int64`, 2003–2016), plus 18 `int64`/`object` columns under `Statistics.# of Delays.*`, `Statistics.Carriers.*`, `Statistics.Flights.*`, and `Statistics.Minutes Delayed.*` | Clean panel dataset covering 29 US airports across 2003–2016 (`52,445,768` total flights). Dot-delimited column names require dictionary mapping or renaming. |
| **Project 09:**  | $4,213 \times 21$ | **0** | 0 | 20 numeric weather/solar-geometry features (`temperature_2_m_above_gnd`, `relative_humidity_2_m_above_gnd`, `mean_sea_level_pressure_MSL`, `total_precipitation_sfc`, `snowfall_amount_sfc`, `total_cloud_cover_sfc`, `high_cloud_cover_high_cld_lay`, `medium_cloud_cover_mid_cld_lay`, `low_cloud_cover_low_cld_lay`, `shortwave_radiation_backwards_sfc`,wind speeds/directions at `10_m`, `80_m`, `900_mb`, `wind_gust_10_m_above_gnd`, `angle_of_incidence`, `zenith`, `azimuth`) + target `generated_power_kw` (`float64`) | Zero nulls or duplicates. Features span very different numeric scales (e.g., pressure $\approx 1015$ mb vs. precipitation $\approx 0$ mm), making `StandardScaler` essential before linear/Ridge regression. |
| **Project 10:**  | $2,200 \times 8$ | **0** | 0 | `N` (`int64`), `P` (`int64`), `K` (`int64`), `temperature` (`float64`), `humidity` (`float64`), `ph` (`float64`), `rainfall` (`float64`), `label` (`object`: 22 unique crop names) | Perfectly balanced multi-class dataset (exactly 100 rows for each of the 22 crops: `apple`, `banana`, `blackgram`, `chickpea`, `coconut`, `coffee`, `cotton`, `grapes`, `jute`, `kidneybeans`, `lentil`, `maize`, `mango`, `mothbeans`, `mungbean`, `muskmelon`, `orange`, `papaya`, `pigeonpeas`, `pomegranate`, `rice`, `watermelon`). Filename has capital `C`. |
| **Project 11:**  | $200 \times 5$ | **0** | 0 | `CustomerID` (`int64`, 1..200), `Gender` (`object`), `Age` (`int64`, 18..70), `Annual Income (k$)` (`int64`, 15..137), `Spending Score (1-100)` (`int64`, 1..99) | Clean 200-row dataset; `CustomerID` is a sequential identifier and `Gender` is categorical, so clustering selects the 3 continuous behavioral/demographic columns (`Age`, `Annual Income (k$)`, `Spending Score (1-100)`). |

### 10.2 Unassigned Datasets (`shared-resources/unassigned-datasets/`)

In strict compliance with portfolio integrity rules (documented in  and ), two CSV files from the original `Python.zip` archive remain classified as **unassigned** because no notebook or script in the original archive implemented an analysis or model for them. Neither dataset is used by any of the 11 projects.

#### 1. `CarPrice_dataset.csv`
- **File Path:**
- **Verified Shape:** `205` rows $\times$ `26` columns (`0` missing values, `0` duplicate rows).
- **Columns & Data Types:**
  - **Identifiers & Categorical (`10` `object` columns):** `CarName`, `fueltype`, `aspiration`, `doornumber`, `carbody`, `drivewheel`, `enginelocation`, `enginetype`, `cylindernumber`, `fuelsystem`.
  - **Integer Specifications (`8` `int64` columns):** `car_ID` (`1..205`), `symboling` (`-2..3`), `curbweight`, `enginesize`, `horsepower`, `peakrpm`, `citympg`, `highwaympg`.
  - **Continuous Dimensions & Target (`8` `float64` columns):** `wheelbase`, `carlength`, `carwidth`, `carheight`, `boreratio`, `stroke`, `compressionratio`, and target column **`price`**.
- **Historical Archive Evidence:** `learning-archive/original-notebooks/ML.ipynb` Cell 1 contained a 10-line leftover snippet referencing `predicted_price = model.predict(new_data_processed)` while reading `solarpowergeneration.csv`, indicating an earlier car-price exercise was overwritten during coursework.
- **Potential Educational Use:** Supervised regression with mixed categorical (`OneHotEncoder` on `fueltype`, `carbody`, `drivewheel`, `enginetype`) and numerical (`StandardScaler`) preprocessing pipelines (`ColumnTransformer`).

#### 2. `optimized_waste_management_data.csv`
- **File Path:**
- **Verified Shape:** `1,461` rows $\times$ `8` columns (`0` missing values, `0` duplicate rows; 4 full years including a leap year, $365 \times 4 + 1 = 1,461$ daily records).
- **Columns & Data Types:**
  - `date` (`object`: daily date strings)
  - `waste_volume` (`float64`)
  - `organic_waste` (`float64`)
  - `recyclable_waste` (`float64`)
  - `hazardous_waste` (`float64`)
  - `collection_frequency` (`object`: categorical collection schedule)
  - `landfill_capacity_used` (`float64`)
  - `recycling_rate` (`float64`)
- **Historical Archive Evidence:** No notebook or script in `learning-archive/` references `optimized_waste_management_data.csv`.
- **Potential Educational Use:** Time-series exploratory data analysis (seasonal waste generation trends by month/day-of-week) or supervised regression predicting `recycling_rate` or `landfill_capacity_used`.

## 11. Data Analysis and Machine-Learning Workflows

### 11.1 End-to-End Analytical & ML Pipeline Architecture

Projects 07 through 11 follow a unified 9-stage data-science lifecycle adapted to each project's learning paradigm:

```mermaid
flowchart LR
    DS["1. Dataset<br/>(data/*.csv)"] --> LD["2. Data Loading<br/>(pd.read_csv + path check)"]
    LD --> CL["3. Data Cleaning<br/>(dropna / fillna / drop_duplicates)"]
    CL --> EX["4. Exploration<br/>(shape, nulls, groupby, corr)"]
    EX --> FP["5. Feature Prep<br/>(Feature selection · Stratified/80-20 Split · StandardScaler)"]
    FP --> AL["6. Algorithm<br/>(Pandas Agg / Linear & Ridge / CART Tree / K-Means++)"]
    AL --> EV["7. Evaluation<br/>(MAE, RMSE, R² / Acc, Macro-F1, CM / Inertia, Silhouette)"]
    EV --> RS["8. Results<br/>(outputs/*.json + CSV export + predict/recommend API)"]
    RS --> VZ["9. Visualization<br/>(150-DPI PNG charts + Streamlit app.py)"]
```

How each project adapts this workflow:

| Pipeline Stage | Project 07 (NBA EDA) | Project 08 (Airlines EDA) | Project 09 (Solar Regression) | Project 10 (Crop Classification) | Project 11 (Mall Clustering) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Dataset** | `nba.csv` ($458 \times 9$) | `airlines.csv` ($4,408 \times 24$) | `solarpowergeneration.csv` ($4,213 \times 21$) | `Crop_recommendation.csv` ($2,200 \times 8$) | `Mall_Customers.csv` ($200 \times 5$) |
| **2–3. Load & Clean** | `dropna(how="all")` ($457$ rows); mean `Salary` & `"Not Listed"` `College` `fillna` | Rename `Airport.Code` $\to$ `Airport_Code`; verify 0 nulls | `drop_duplicates().dropna()` (0 nulls removed) | `drop_duplicates().dropna()` (0 nulls removed) | `drop_duplicates().dropna()` (0 nulls removed) |
| **4–5. Explore & Prep** | Groupby `Team`, `Position`, `College`; boolean masks (`Age > 30`, `Texas & Age < 25`) | Groupby `Airport_Code`, `Time.Year`, `Time.Month`; sum 5 delay causes | 20 features $\to$ `generated_power_kw`; 80/20 split (`3370/843`); `StandardScaler` fit on train | 7 features $\to$ 22 encoded labels (`0..21`); stratified 80/20 split (`1760/440`); `StandardScaler` fit on train | Select 3 numeric features (`Age`, `Annual Income`, `Spending Score`); `StandardScaler` fit on all 200 rows |
| **6. Algorithm** | Descriptive statistics (mean, median, sum, counts) | Volume-weighted delay & on-time percentages | `LinearRegression` vs. `Ridge(alpha=10.0)` (+ `RandomForestRegressor` in sklearn) | CART `DecisionTreeClassifier` (Gini impurity) | `KMeans` with k-means++ ($n_{\text{init}}=10$, sweep $K=2..11$, default $K=5$) |
| **7. Evaluation** | Null-reduction audit (`104 -> 0`) | Delay rate (`20.19%`) & On-time rate (`77.78%`) | Train & Test MAE (`391.79`), MSE, RMSE (`507.53`), $R^2$ (`0.7180`) | Test Accuracy (`99.32%`), Macro Precision (`0.9934`), Macro Recall (`0.9932`), Macro F1 (`0.9932`), $22 \times 22$ CM | Elbow Inertia (`168.25` at $K=5$) & Euclidean Silhouette Score (`0.4166` at $K=5$) |
| **8–9. Results & Viz** | `nba_summary.json` + 3 PNGs + Streamlit explorer | `airlines_summary.json` + 3 PNGs + Streamlit explorer | `solar_metrics.json` + 3 diagnostic PNGs + `predict()` + Streamlit UI | `crop_metrics.json` + 3 PNGs + `recommend()` + CLI args + Streamlit UI | `segmentation_report.json` + `segmented_customers.csv` + 3 PNGs + dynamic-$K$ Streamlit UI |

### 11.2 Paradigm Comparison: EDA, Visualization, Regression, Classification, and Clustering

- **Data Analysis (Projects 07 & 08):** Focuses on cleaning anomalies and summarizing historical facts already present in the dataset (e.g., *"What was the total payroll of each NBA team?"* or *"Which FAA category caused the most flight delays between 2003 and 2016?"*). It is descriptive rather than predictive.
- **Data Visualization (`matplotlib_cleaned.ipynb` & Projects 07–11):** Encodes numerical distributions (boxplots, histograms/KDE), categorical comparisons (horizontal/stacked bar charts), feature relationships (correlation heatmaps, scatter plots), and model diagnostics (residual plots, confusion matrices, Elbow/Silhouette curves) into graphical form.
- **Supervised Regression (Project 09):** Learns a mapping $f(X) \to \hat{y} \in \mathbb{R}$ from labeled training pairs $(X_i, y_i)$ where the target $y_i$ (`generated_power_kw`) is a **continuous real number**. Evaluated by how close $\hat{y}$ is to $y$ in physical units (MAE and RMSE in kW) and proportion of variance explained ($R^2$).
- **Supervised Classification (Project 10 & `ml_diabetes_experiment_cleaned.ipynb`):** Learns a decision boundary $f(X) \to \hat{c} \in \{0, \dots, C-1\}$ from labeled training pairs where the target is a **discrete category** (22 crop species or binary above/below-median diabetes progression). Evaluated by classification accuracy, per-class/macro Precision, Recall, F1, and the confusion matrix.
- **Unsupervised Clustering (Project 11):** Operates on **unlabeled feature vectors** $X_i \in \mathbb{R}^d$ (no ground-truth target column $y$ exists) to partition observations into $K$ cohesive groups minimizing within-cluster variance (Inertia) and maximizing cluster separation (Silhouette Score).

### 11.3 Leakage Prevention, Reproducibility, and Dual-Backend Design

1. **Strict Preprocessing Leakage Prevention:** In both Project 09 (`src/model.py` lines 71–73, 81–83) and Project 10 (`src/model.py` lines 91–92), `train_test_split` / `stratified_split` is executed *before* scaling, `self.scaler.fit_transform(X_train)` learns $\mu_{\text{train}}$ and $\sigma_{\text{train}}$ from the training fold only, and `self.scaler.transform(X_test)` scales the test fold using the training statistics.
2. **Deterministic Reproducibility (`random_state=42`):** Every train/test split, tree builder, random forest, and K-Means++ initializer across Projects 09, 10, and 11 defaults to `random_state=42`, ensuring identical metrics and charts across runs.
3. **Transparent Dual-Backend Architecture:** None of the pure-NumPy fallback modules (`fallback_ols.py`, `fallback_tree.py`, `fallback_kmeans.py`) pretend to be `scikit-learn`. Each pipeline records `"backend": "scikit-learn"` or `"backend": "numpy-*-fallback"` as the first field in its JSON report (`solar_metrics.json`, `crop_metrics.json`, `segmentation_report.json`) and displays that backend badge in the Streamlit UI caption.

## 12. Database and Backend Engineering

### 12.1 SQLite Persistence Architecture Across Projects 01, 03, 04, 05, and 06

SQLite (`sqlite3` from the Python standard library) is the primary and default relational database across all five database-backed projects (**Projects 01, 03, 04, 05, and 06**). Every SQLite service follows a consistent set of backend engineering practices:

| Architectural Aspect | Implementation Across Projects 01, 03, 04, 05, 06 |
| :--- | :--- |
| **Database File Location & Git Exclusion** | Web apps (`web_app.py`) default to `projects/<project>/data/<name>.db` (overridable via `BANK_DB_PATH` in Project 01 and `STUDENT_DB_PATH` in Project 06); CLI demos (`main.py --demo`) use `projects/<project>/outputs/demo_<name>.db`; unit tests (`tests/test_*.py`) use `":memory:"` (Projects 01, 03, 04, 05) or `tempfile.TemporaryDirectory()` (Project 06). All `*.db`, `*.sqlite`, and `*.sqlite3` files are excluded in  and blocked from being committed by . |
| **Connection & Threading Configuration** | Opened via `sqlite3.connect(str(self.db_path), check_same_thread=False)` so FastAPI worker threads can share the service connection safely during local demonstration runs, with `self._conn.row_factory = sqlite3.Row` enabling column-name indexing (`row["balance"]`). |
| **Idempotent Schema Initialization** | Every constructor calls `_init_schema()` (or `initialize_schema()` in Project 06), which executes `CREATE TABLE IF NOT EXISTS ...` statements and commits immediately. |
| **Transactional Context Managers** | Multi-statement mutations in Projects 01, 03, 04, and 05 execute inside `with self._conn:`, which automatically issues `COMMIT` on block completion or `ROLLBACK` if an exception is raised. Moreover, every service class implements `__enter__` and `__exit__` so callers can write `with BankingService(...) as svc:` to close the connection deterministically. |
| **Parameterized SQL Queries** | Every `SELECT`, `INSERT`, `UPDATE`, and `DELETE` passes user values via parameter tuples (`?` placeholders in SQLite), eliminating SQL injection vulnerabilities. |

### 12.2 Optional MySQL Integration in Project 06

Only **Project 06 (`06-student-database-manager`)** includes an optional MySQL backend (`StudentDatabase(backend="mysql")`), honoring its origin in `learning-archive/original-notebooks/sql.ipynb`. Its design ensures MySQL is never required to run tests or default demos:
- **Lazy Driver Import:** `import mysql.connector` executes inside `StudentDatabase._connect()` only when `self.backend == "mysql"`. If `mysql-connector-python` is not installed, it raises an actionable `ImportError("Install mysql-connector-python for MySQL backend or use --backend sqlite.")`.
- **Environment-Variable Configuration:** Reads `DB_HOST` (default `"localhost"`), `DB_PORT` (default `"3306"`), `DB_USER` (default `"root"`), `DB_PASSWORD` (mandatory—raises `EnvironmentError` if unset), and `DB_NAME` (default `"student_db"`), matching .
- **Placeholder & DDL Adaptation:** `self._placeholder` switches between `"?"` (SQLite) and `"%s"` (MySQL), `initialize_schema()` switches between `INTEGER PRIMARY KEY AUTOINCREMENT` and `INT AUTO_INCREMENT PRIMARY KEY`, and `add_course()` switches between `INSERT OR IGNORE` and `INSERT IGNORE`.

### 12.3 FastAPI Application Design, Pydantic Models, and REST Patterns

Projects **01, 02, 03, 04, 05, and 06** each provide a `web_app.py` module implementing a self-contained **FastAPI** application (`app = FastAPI(title=..., version="2.0.0")`). Key backend patterns across these 6 apps include:

```mermaid
sequenceDiagram
    participant Browser as Browser SPA / API Client
    participant FastAPI as FastAPI Router (web_app.py)
    participant Guard as require_api_key (Projects 01 & 06)
    participant Pydantic as Pydantic BaseModel Validator
    participant Service as Domain Service (src/*.py)
    participant SQLite as SQLite Database (data/*.db)

    Browser->>FastAPI: HTTP Request (GET or POST /api/*)
    alt Projects 01 & 06 (Protected Endpoints)
        FastAPI->>Guard: Depends(require_api_key) checks X-API-Key header
        Guard-->>Browser: 401 Unauthorized (if missing or hmac.compare_digest fails)
    end
    alt POST Request with JSON Body
        FastAPI->>Pydantic: Parse & validate JSON payload into BaseModel
        Pydantic-->>Browser: 422 Unprocessable Entity (if schema types invalid)
    end
    FastAPI->>Service: Invoke domain method (e.g. transfer(), place_order(), play_round())
    Service->>SQLite: Execute parameterized SQL (?) inside transaction
    SQLite-->>Service: Return sqlite3.Row result
    alt Domain Validation / Business Rule Error
        Service-->>FastAPI: Raise ValueError / KeyError / InsufficientFundsError / PermissionError
        FastAPI-->>Browser: 400 Bad Request or 404 Not Found ({"detail": str(exc)})
    else Success
        Service-->>FastAPI: Return frozen dataclass or summary dict
        FastAPI-->>Browser: 200 OK (JSON / PlainTextResponse / FileResponse)
    end
```

Comparison of FastAPI features used across Projects 01–06:

| Project | FastAPI Title | Pydantic Request Models | Response Classes Used | API Authentication Guard |
| :---: | :--- | :--- | :--- | :--- |
| **01** | `OOP Banking Management System` | `CreateAccountRequest`, `DepositRequest`, `WithdrawRequest`, `TransferRequest` | Default JSON, `HTMLResponse`, `PlainTextResponse` | `Depends(require_api_key)` (`X-API-Key` vs. `BANK_API_TOKEN`, default `local-bank-demo-key`) |
| **02** | `CLI File Manager — Web Explorer` | None (GET query params `q`, `path`) | Default JSON, `HTMLResponse` | None (local read-only explorer on `outputs/demo_workspace`) |
| **03** | `Ride-Sharing Management Console` | `BookRideRequest` | Default JSON, `HTMLResponse` | None (local dispatch simulator) |
| **04** | `Akshay Restaurant POS` | `PlaceOrderRequest` | Default JSON, `HTMLResponse` | None (local POS simulator) |
| **05** | `Even-Odd & Number Arcade` | `PlayRequest` | Default JSON, `HTMLResponse` | None (local virtual-coin arcade) |
| **06** | `Student Information Management Portal` | `AddStudentRequest`, `GradeRequest`, `AttendanceRequest` | Default JSON, `HTMLResponse`, `PlainTextResponse`, `FileResponse` | `Depends(require_api_key)` (`X-API-Key` vs. `STUDENT_PORTAL_API_KEY`, default `local-student-demo-key`) |

## 13. Security Engineering

### 13.1 Implemented Security Mechanisms and Code Evidence

Every security mechanism documented in  has been verified directly against the repository source code and automated test suite:

| Security Mechanism | 1. Risk Addressed | 2. How Repository Implements It | 3. Relevant Source File(s) | 4. How It Is Tested | 5. Known Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PBKDF2-HMAC-SHA256 Password KDF + Legacy Auto-Migration** | Plaintext password exposure and high-speed GPU dictionary/rainbow-table cracking against fast unsalted or single-pass SHA-256 hashes. | Generates a 16-byte CSPRNG salt (`secrets.token_hex(16)`) per account and derives a 256-bit key via `hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), 260_000).hex()`, storing `pbkdf2_sha256$260000$<dk>`. `_verify_password()` uses `hmac.compare_digest()` and transparently upgrades legacy `sha256(f"{salt}:{password}")` rows on login. |  (lines 131–227) | `test_pbkdf2_hash_format_and_legacy_migration` in  (lines 68–89) | Password minimum length is 4 characters (`len(password) < 4`) to allow 4-digit demo PINs (`demo1234`). |
| **3-Strike Account Lockout** | Online brute-force PIN/password guessing against bank accounts. | Tracks consecutive failures in `accounts.failed_attempts`; upon `attempts >= 3` (`MAX_FAILED_ATTEMPTS`), sets `is_locked = 1` in SQLite and raises `AccountLockedError` on all subsequent login, deposit, withdrawal, or transfer attempts. |  (lines 193–227, 234, 338) | `test_account_locks_after_three_failed_attempts` in  (lines 42–50) | No time-based auto-expiry or admin unlock endpoint; creates a potential denial-of-service vector if an attacker intentionally locks a known account number. |
| **`X-API-Key` Header Guards with Constant-Time Comparison** | Unauthenticated access to banking ledger/mutation routes (Project 01) and student record/grade/export routes (Project 06), plus timing side-channel leaks during token comparison. | FastAPI dependency `require_api_key(x_api_key: Optional[str] = Header(default=None))` checks `if not x_api_key or not hmac.compare_digest(x_api_key, API_TOKEN): raise HTTPException(status_code=401, ...)` on all `/api/*` endpoints. |  (lines 21–27) &  (lines 21–27) | `test_api_auth_guard_rejects_unauthenticated` in `projects/01/tests/test_bank.py` (lines 91–104) & `projects/06/tests/test_database.py` (lines 48–59) | Uses a shared static demo API token (`local-bank-demo-key` / `local-student-demo-key`) embedded in the single-page HTML JS for local convenience; not a replacement for per-user sessions/OAuth2 or TLS. |
| **Workspace Path Sandboxing & Zip Slip Prevention** | Arbitrary file read/write/delete outside the workspace via `../` relative traversal, absolute paths, or crafted `.zip` archive member filenames. | `_safe_path(rel_path)` computes `candidate = (self.root / rel_path).resolve()` and raises `PermissionError` if `candidate != self.root and self.root not in candidate.parents`. `restore_backup()` passes every `zf.infolist()` member through `_safe_path()`. |  (lines 53–57, 185–198) | `test_path_traversal_blocked` and `test_backup_and_restore` in  | `backup_workspace(backup_zip)` resolves `out = Path(backup_zip).resolve()` without restricting the output `.zip` destination to `self.root` (so backups can be saved outside the workspace root, such as `outputs/workspace_backup.zip`). |
| **SHA-256 Content Hashing & Null-Byte Binary Guard** | False duplicate detection from filename-only checks, and terminal/browser corruption from previewing binary files as UTF-8 text. | `find_duplicates()` computes `hashlib.sha256(p.read_bytes()).hexdigest()`. `preview_text()` reads up to 16 KB (`[:16384]`) and raises `ValueError("Binary file preview is disabled for safety.")` if `b"\x00" in raw`. |  (lines 142–148, 167–175) | `test_duplicate_detection_and_analytics` & `test_create_no_silent_overwrite_and_preview` in `test_file_manager.py` | Full-file `.read_bytes()` in `find_duplicates()` loads the entire file into RAM during hashing. |
| **Parameterized SQL Queries (`?` / `%s`)** | SQL Injection (SQLi) across user-supplied search queries, account numbers, names, emails, or IDs. | Every database call across Projects 01, 03, 04, 05, and 06 binds values via DB-API parameter tuples (`?` for SQLite, `%s` for MySQL). Dynamic `WHERE` clauses in Project 01 (`get_transactions`) and Project 06 (`list_students`) append only static SQL fragments while binding `%query%` via parameter tuples. | `projects/01/src/bank.py`, `projects/03/src/ride_sharing.py`, `projects/04/src/billing.py`, `projects/05/src/engine.py`, `projects/06/src/database.py` | Exercised across all database unit tests (`test_bank.py`, `test_ride_sharing.py`, `test_billing.py`, `test_engine.py`, `test_database.py`) | None; all SQL queries use parameterized bindings. |
| **PII Masking & Safe Configurable Demo UPI URIs** | Exposure of rider/driver phone numbers, customer payment card numbers, or personal merchant UPI IDs. | `mask_phone()` masks all but the last 4 digits (`******3210`) before DB storage (Project 03); `mask_card_number()` returns `**** **** **** 4242` (Project 04); `build_upi_uri()` reads `UPI_VPA` from env (defaulting to `demo-restaurant@upi`). | `projects/03/src/ride_sharing.py` (lines 33–37) & `projects/04/src/billing.py` (lines 57–67) | `test_phone_masking_and_fare_tiers` (Project 03) & `test_card_masking_and_demo_upi` (Project 04) | `mask_card_number()` is a standalone helper function not currently invoked inside `place_order()`. |

### 13.2 Automated Full-Repository Security & Privacy Scanner (`scripts/security_scan.py`)

 is a zero-dependency Python scanner that audits the entire repository (**146 files** across root, `projects/`, `scripts/`, `docs/`, `.github/`, `learning-archive/`, and `shared-resources/`), skipping only `.git`, `.venv`, `venv`, `__pycache__`, `.ipynb_checkpoints`, `.pytest_cache`, and `scripts/security_scan.py` itself.

1. **Prohibited File & Artifact Checks (`scripts/security_scan.py` lines 102–112):**
   - Fails if any `.env` or `.env.local` file exists anywhere in the working tree (`"Committed .env secret file"`).
   - Fails if any file named `qr.jpeg` (case-insensitive) is present (`"Private payment QR image present in public package"`).
   - Runs `git ls-files -z` and fails if any `.db`, `.sqlite`, or `.sqlite3` file is tracked by Git (`"Committed SQLite database file"`).
2. **Eight General Regex Detection Rules (`PATTERNS` in `scripts/security_scan.py` lines 26–45):**
   - `Hardcoded Windows User Path`: `r"C:\\+Users\\+"` (case-insensitive)
   - `Likely Mobile Phone Number`: `r"(?<![\d/\\])[6-9]\d{9}(?!\d|\.py\b)"` (skipped inside `.csv` files so numeric columns like 7-to-8 digit NBA salaries do not trigger false positives, while enforced on all `.py`, `.md`, `.ipynb`, `.json`, `.txt`, and config files)
   - `Non-Demo UPI Payment Identifier`: `r"upi://pay\?pa=(?!demo[-_a-z0-9]*@upi)[A-Za-z0-9._-]+@[A-Za-z0-9._-]+"`
   - `Hardcoded Password Assignment`: `r'\b(?:db_?password|passwd|password|secret_?key)\s*=\s*["\x27](?!<|your_|demo|local-|pass\d|secret\d|wrong\d|bad\d)[^"\x27]{4,}["\x27]'`
   - `Private Key Material`: `r"BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY"`
   - `Potential GitHub Token`: `r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"`
   - `Potential AWS Access Key`: `r"\bAKIA[0-9A-Z]{16}\b"`
   - `Potential Secret API Key`: `r"\bsk-[A-Za-z0-9]{20,}\b"`
3. **Deep Jupyter Notebook Inspection (`scan_notebook` lines 58–74):**
   - Parses every `.ipynb` file as JSON and scans both the concatenated `source` lines of every cell (`code`, `markdown`, `raw`) **and** the JSON-serialized `outputs` of every code cell so leaked paths or phone numbers in saved notebook outputs cannot evade detection.
   - Crucially, `security_scan.py` contains **zero hardcoded personal identifiers** in its own code and prints only `(rel_path, location, rule_name)` on failure—never echoing matched secret values to stdout or CI logs.

### 13.3 Historical Archive Sanitization and Asset Quarantine

As documented in [FILE\_CHANGE\_REPORT.md](docs/FILE_CHANGE_REPORT.md) and [GITHUB\_READINESS\_REPORT.md](docs/GITHUB_READINESS_REPORT.md), five categories of sensitive data were sanitized from `learning-archive/` and root docs prior to release:
1. **Personal UPI QR Image (`qr.jpeg`):** Removed from the public repository, added to `.gitignore` (`learning-archive/original-assets/qr.jpeg`), and documented in .
2. **Personal UPI String in `basic.ipynb` Cell 64:** Replaced with `upi://pay?pa=demo-merchant@upi&pn=AkshayRestaurant&am={final_amount}&cu=INR`.
3. **Hardcoded MySQL Password in `sql.ipynb` Cells 3, 13, 14:** Replaced with `password=os.getenv("DB_PASSWORD", "<YOUR_DB_PASSWORD>")`.
4. **Realistic Phone Numbers in `Oops.ipynb`, `sql.ipynb`, and Demo Fixtures:** Replaced across all code cells, saved outputs, and demo seed functions (`projects/03` and `projects/06`) with unmistakable synthetic `000000xxxx` placeholders (`0000000000` through `0000003210`).
5. **Local Windows User Directory Paths in `Panda.ipynb`, `Panda (2).ipynb`, `ML.ipynb`, and Docs:** Replaced with `<LOCAL_USER_DIR>/Downloads\airlines.csv` in archived notebooks and portable `pathlib.Path` lookups in `projects/`.

### 13.4 Security Limitations and Threat Model Disclosure

Passing `python scripts/security_scan.py` (`0 findings across 147 scanned files`) does **not** mean the applications are hardened for untrusted public internet deployment. Reviewers and developers must note the following architectural limitations:
- **Automated Scanner Scope:** Regex-based static scanners detect known syntactic patterns (tokens, keys, phone numbers, hardcoded passwords) but cannot detect business-logic flaws, missing authorization checks, or runtime vulnerabilities in third-party dependencies.
- **Static Demo API Keys in Client HTML (Projects 01 & 06):** The FastAPI dashboards in `projects/01-oop-banking-system/web_app.py` and `projects/06-student-database-manager/web_app.py` embed the default demo `X-API-Key` header (`local-bank-demo-key` and `local-student-demo-key`) in their inline `<script>` tags so the browser UI functions locally without a login screen. Consequently, anyone who can reach `GET /` on those servers can read the demo API key from the page source.
- **InnerHTML Rendering in Demo Dashboards:** The embedded JavaScript in `web_app.py` (Projects 01–06) populates table rows using template literals assigned to `.innerHTML` (`<td>${a.holder_name}</td>`). In a multi-user public deployment, unescaped user-supplied strings rendered via `.innerHTML` would be vulnerable to stored Cross-Site Scripting (XSS); production frontends should use `.textContent` or HTML-entity escaping.
- **No Rate Limiting or TLS Termination:** The Uvicorn dev servers run over plaintext HTTP without request rate limiting or CSRF tokens.

## 14. Testing and Code Quality

### 14.1 Testing Infrastructure and Dual-Runner Architecture

The repository's test architecture is designed so every project can be verified either as part of a single monorepo run or as an isolated standalone package:
- **Test Framework Compatibility:** All 11 test files (`projects/*/tests/test_*.py`) are authored using standard `unittest.TestCase` classes and assertions (`assertEqual`, `assertTrue`, `assertFalse`, `assertIn`, `assertIsInstance`, `assertIsNone`, `assertGreater`, `assertGreaterEqual`, `assertRaises`). Because `pytest` natively discovers and runs `unittest.TestCase` subclasses, every test suite runs identically under both `pytest` and `python -m unittest`.
- **Root Pytest Configuration ():**
  ```toml
  [tool.pytest.ini_options]
  testpaths = ["projects"]
  python_files = ["test_*.py"]
  addopts = "-v"
  ```
- **Subprocess Test Isolation ():** Because multiple projects define top-level `src` packages (`src.bank`, `src.file_manager`, `src.analysis`, `src.model`) and `web_app.py` modules, running a single Python process across all 11 projects at once could cause `sys.modules["src"]` or `sys.modules["web_app"]` namespace collisions. `scripts/run_all_tests.py` solves this by spawning a separate subprocess (`subprocess.run(cmd, cwd=str(pdir), capture_output=True, text=True)`) with `cwd` set to each individual project directory (`projects/01-*` through `projects/11-*`).
- **Database & Filesystem Test Isolation:**
  - Projects 01, 03, 04, and 05 pass `":memory:"` to their SQLite service constructors in `setUp()` and close the connection in `tearDown()` (plus `os.environ["BANK_DB_PATH"] = ":memory:"` in Project 01's API auth guard test).
  - Projects 02 and 06 create a `tempfile.TemporaryDirectory()` in `setUp()` and call `self.tmp.cleanup()` in `tearDown()` (plus `os.environ["STUDENT_DB_PATH"] = ":memory:"` in Project 06's API auth guard test).
  - Projects 07, 08, 09, 10, and 11 read their project's `data/*.csv` file in read-only mode and direct all generated JSON reports, CSV exports, and PNG charts into a `with tempfile.TemporaryDirectory() as tmp:` directory so running tests never modifies files under `projects/*/outputs/`.

### 14.2 Historical vs. Current Verification Results

In accordance with Section 3.4 of the documentation rules, the table below compares the **historical verification results** recorded in  (Part 2.1) against the **current live verification** executed during the creation of this technical guide on **2026-11-29** (`Python 3.11.2`, Linux x86_64 sandbox):

| Project Directory | Test File & Test Class | Individual Test Methods | Historical Report (`QUALITY_AND_TESTING_REPORT.md`) | Current Live Execution (`2026-11-29`, Python `3.11.2`) |
| :--- | :--- | :--- | :---: | :---: |
| `01-oop-banking-system` | `tests/test_bank.py` (`TestBankingService`) | `test_deposit_and_decimal_precision`, `test_withdraw_with_auth_and_overdraft_protection`, `test_atomic_account_transfer`, `test_self_transfer_rejected`, `test_account_locks_after_three_failed_attempts`, `test_monthly_interest_and_statement`, `test_invalid_inputs_rejected`, `test_pbkdf2_hash_format_and_legacy_migration`, `test_api_auth_guard_rejects_unauthenticated` | 9 passed (`2.543s`) | **9 passed (`1.890s`) — PASS** |
| `02-cli-file-manager` | `tests/test_file_manager.py` (`TestWorkspaceFileManager`) | `test_create_no_silent_overwrite_and_preview`, `test_path_traversal_blocked`, `test_duplicate_detection_and_analytics`, `test_batch_rename_dry_run_vs_execute`, `test_backup_and_restore` | 5 passed (`0.060s`) | **5 passed (`0.005s`) — PASS** |
| `03-ride-sharing-oop-system` | `tests/test_ride_sharing.py` (`TestRidePlatform`) | `test_phone_masking_and_fare_tiers`, `test_ride_lifecycle_and_rating`, `test_invalid_transition_rejected` | 3 passed (`0.049s`) | **3 passed (`0.002s`) — PASS** |
| `04-restaurant-billing-and-qr-payment` | `tests/test_billing.py` (`TestRestaurantPOS`) | `test_decimal_billing_and_coupons`, `test_order_deducts_stock_and_updates_analytics`, `test_invalid_coupon_and_excess_stock_rejected`, `test_card_masking_and_demo_upi` | 4 passed (`0.052s`) | **4 passed (`0.002s`) — PASS** |
| `05-even-odd-number-betting-game` | `tests/test_engine.py` (`TestGameService`) | `test_all_three_modes_and_leaderboard`, `test_validation_rejects_bad_bets_and_choices`, `test_reset_restores_balance` | 3 passed (`0.051s`) | **3 passed (`0.002s`) — PASS** |
| `06-student-database-manager` | `tests/test_database.py` (`TestStudentDatabase`) | `test_crud_duplicate_protection_and_performance`, `test_csv_export_import_pdf_and_backup`, `test_api_auth_guard_rejects_unauthenticated` | 3 passed (`0.227s`) | **3 passed (`0.153s`) — PASS** |
| `07-nba-player-data-analysis` | `tests/test_analysis.py` (`TestNBAAnalysis`) | `test_load_and_clean`, `test_pipeline_creates_charts` | 2 passed (`1.512s`) | **2 passed (`0.490s`) — PASS** |
| `08-airline-flight-delay-analysis` | `tests/test_analysis.py` (`TestAirlineAnalysis`) | `test_load_and_summary`, `test_pipeline_generates_charts` | 2 passed (`1.484s`) | **2 passed (`0.479s`) — PASS** |
| `09-solar-power-generation-prediction` | `tests/test_model.py` (`TestSolarPowerPredictor`) | `test_train_evaluate_and_predict` | 1 passed (`1.577s`) | **1 passed (`0.565s`) — PASS** |
| `10-crop-recommendation-system` | `tests/test_model.py` (`TestCropRecommender`) | `test_train_evaluate_and_recommend`, `test_invalid_ph_raises` | 2 passed (`3.591s`) | **2 passed (`2.372s`) — PASS** |
| `11-mall-customer-segmentation` | `tests/test_model.py` (`TestMallSegmentation`) | `test_segmentation_pipeline` | 1 passed (`1.772s`) | **1 passed (`0.693s`) — PASS** |
| **Repository Totals** | **11 Test Suites** | **35 Individual Test Methods** | **11/11 Suites, 35/35 Tests, 0 Failed, 0 Skipped** | **11/11 Suites, 35/35 Tests, 0 Failed, 0 Skipped** |

Additional verification checks compared:
- **Bytecode Compilation (`python3 -m compileall -q projects scripts`):** Historical: `0 errors` $\to$ Current (`2026-11-29`): **`0 errors` (exit code 0)**.
- **Full-Repository Security & Privacy Scan (`python3 scripts/security_scan.py`):** Historical: `SECURITY SCAN PASSED: 0 findings across 146 baseline scanned files (147 including `Repository_Technical_Guide.md`) (entire repository).` $\to$ Current (`2026-11-29`): **`SECURITY SCAN PASSED: 0 findings across 147 scanned files (entire repository).`**
- **Ruff Linter (`ruff check projects scripts`):** Configured in  and `.github/workflows/ci.yml`. *(Note: `ruff` and `pytest` binaries are not pre-installed in the offline verification sandbox; tests executed via the `unittest` runner in `scripts/run_all_tests.py`.)*

### 14.3 Linting (`ruff`), Compilation (`compileall`), and Dependency Strategy

- **Ruff Configuration ():**
  - `line-length = 100`
  - `target-version = "py311"`
  - `exclude = ["learning-archive", ".venv", "__pycache__"]` (prevents historical notebooks and intentionally preserved raw scripts like `my2.py` and `my.py` in `learning-archive/` from triggering lint errors)
  - `[tool.ruff.lint]`: `select = ["E", "F", "W", "I", "B"]` (pycodestyle errors/warnings `E`/`W`, Pyflakes `F`, isort import sorting `I`, and flake8-bugbear `B`), with `ignore = ["E501"]` (line-length handled flexibly for embedded HTML templates and SQL strings).
- **Consolidated vs. Per-Project Dependency Strategy:**
  - Root  pins major-version ranges (`>=X.Y.Z,<NextMajor`) across all 11 core packages so CI and full-repo developers can run `pip install -r requirements.txt` once.
  - Each `projects/<NN-name>/requirements.txt` lists only the minimal packages required by that specific project (for example, `projects/01-oop-banking-system/requirements.txt` lists only `fastapi>=0.110.0` and `uvicorn>=0.29.0`, while `projects/02-cli-file-manager/requirements.txt` notes that the CLI requires the Python standard library only).
  - Optional project-specific extras are commented clearly in both root `requirements.txt` and per-project `requirements.txt`:
    - `qrcode>=7.4` and `Pillow>=10.0` (Project 04 optional PNG QR image rendering)
    - `mysql-connector-python>=8.3.0` (Project 06 optional MySQL backend)

## 15. Development Environment and Setup

### 15.1 Prerequisites
- **Python:** Python `3.11` or `3.12` (verified on Python `3.11.2`; GitHub Actions CI tests both `3.11` and `3.12`).
- **Git:** For cloning the repository and running `scripts/security_scan.py` (which invokes `git ls-files -z` to verify that no `.db` files are tracked by Git).
- **OS Support:** Cross-platform (Linux, macOS, and Windows PowerShell).

### 15.2 Step-by-Step Setup (Linux / macOS vs. Windows PowerShell)

**Linux / macOS (Bash / Zsh):**
```bash
git clone https://github.com/Akshay-Budarapu/Python-Mini-Projects.git
cd Python-Mini-Projects

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Upgrade pip and install consolidated dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/Akshay-Budarapu/Python-Mini-Projects.git
cd Python-Mini-Projects

# Create and activate virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# Upgrade pip and install consolidated dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 15.3 Environment Variables and Configuration

No `.env` file is required to run any of the 11 projects in their default local SQLite/demo configurations. Optional environment variables can be set in your shell (or copied from `.env.example` in Projects 04 and 06—never commit `.env` files):

| Project | Environment Variable | Default Value | Purpose |
| :---: | :--- | :--- | :--- |
| **01** | `BANK_DB_PATH` | `projects/01-oop-banking-system/data/banking.db` | Override SQLite database path (use `:memory:` for ephemeral testing). |
| **01** | `BANK_API_TOKEN` | `local-bank-demo-key` | Override expected `X-API-Key` header token for `/api/*` endpoints. |
| **04** | `UPI_VPA` | `demo-restaurant@upi` | Configurable demo UPI Virtual Payment Address in `build_upi_uri()`. |
| **04** | `MERCHANT_NAME` | `AkshayRestaurant` | Configurable merchant name in `build_upi_uri()`. |
| **06** | `STUDENT_DB_PATH` | `projects/06-student-database-manager/data/students.db` | Override SQLite database path for `web_app.py`. |
| **06** | `STUDENT_PORTAL_API_KEY` | `local-student-demo-key` | Override expected `X-API-Key` header token for `/api/*` endpoints. |
| **06** | `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | `localhost`, `3306`, `root`, *(required)*, `student_db` | Connection settings when instantiating `StudentDatabase(backend="mysql")`. |

## 16. Execution Guide for All Projects

Always run project commands from the repository root using a subshell `(cd projects/<folder> && ...)` (on Linux/macOS) or `Push-Location projects\<folder>; ...; Pop-Location` (on Windows PowerShell) so your terminal's working directory remains at the repository root:

| # | Project Directory | Headless CLI / Batch Command | Web / Interactive Dashboard Command | Desktop GUI Command | Primary Outputs Generated |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | `projects/01-oop-banking-system` | `(cd projects/01-oop-banking-system && python main.py --demo)` or `python main.py --statement ACC-1001` | `(cd projects/01-oop-banking-system && uvicorn web_app:app --reload)` | — | `outputs/demo_banking.db` (CLI) or `data/banking.db` (Web) + console statement |
| **02** | `projects/02-cli-file-manager` | `(cd projects/02-cli-file-manager && python main.py --demo)` (also `--analytics`, `--duplicates`, `--search <q>`) | `(cd projects/02-cli-file-manager && uvicorn web_app:app --reload)` | — | `outputs/demo_workspace/*`, `outputs/operations.jsonl`, `outputs/workspace_backup.zip` |
| **03** | `projects/03-ride-sharing-oop-system` | `(cd projects/03-ride-sharing-oop-system && python main.py --demo)` | `(cd projects/03-ride-sharing-oop-system && uvicorn web_app:app --reload)` | — | `outputs/demo_rides.db` (CLI) or `data/rides.db` (Web) + console JSON analytics |
| **04** | `projects/04-restaurant-billing-and-qr-payment` | `(cd projects/04-restaurant-billing-and-qr-payment && python main.py --demo)` | `(cd projects/04-restaurant-billing-and-qr-payment && uvicorn web_app:app --reload)` | — | `outputs/demo_restaurant.db`, `outputs/demo_receipt.txt`, `data/restaurant.db` |
| **05** | `projects/05-even-odd-number-betting-game` | `(cd projects/05-even-odd-number-betting-game && python main.py --demo)` | `(cd projects/05-even-odd-number-betting-game && uvicorn web_app:app --reload)` | `python main.py --gui` *(see Troubleshooting 17.3)* | `outputs/demo_game.db` (CLI) or `data/game.db` (Web) |
| **06** | `projects/06-student-database-manager` | `(cd projects/06-student-database-manager && python main.py --demo)` | `(cd projects/06-student-database-manager && uvicorn web_app:app --reload)` | `(cd projects/06-student-database-manager && python main.py --gui)` | `outputs/demo_students.db`, `outputs/student_report.pdf`, `outputs/students_backup.db` |
| **07** | `projects/07-nba-player-data-analysis` | `(cd projects/07-nba-player-data-analysis && python main.py)` | `(cd projects/07-nba-player-data-analysis && streamlit run app.py)` | — | `outputs/nba_summary.json` + 3 PNG charts in `outputs/` |
| **08** | `projects/08-airline-flight-delay-analysis` | `(cd projects/08-airline-flight-delay-analysis && python main.py)` | `(cd projects/08-airline-flight-delay-analysis && streamlit run app.py)` | — | `outputs/airlines_summary.json` + 3 PNG charts in `outputs/` |
| **09** | `projects/09-solar-power-generation-prediction` | `(cd projects/09-solar-power-generation-prediction && python main.py)` | `(cd projects/09-solar-power-generation-prediction && streamlit run app.py)` | — | `outputs/solar_metrics.json` + 3 diagnostic PNG charts in `outputs/` |
| **10** | `projects/10-crop-recommendation-system` | `(cd projects/10-crop-recommendation-system && python main.py --N 90 --P 42 --K 43 --temperature 20.8 --humidity 82 --ph 6.5 --rainfall 203)` | `(cd projects/10-crop-recommendation-system && streamlit run app.py)` | — | `outputs/crop_metrics.json` + 3 PNG charts in `outputs/` |
| **11** | `projects/11-mall-customer-segmentation` | `(cd projects/11-mall-customer-segmentation && python main.py)` | `(cd projects/11-mall-customer-segmentation && streamlit run app.py)` | — | `outputs/segmentation_report.json`, `outputs/segmented_customers.csv` + 3 PNG charts |

## 17. Troubleshooting

1. **`401 Unauthorized` when clicking "Statement", "Export CSV", or "Download PDF Report" links in the browser (Projects 01 & 06):**
   - **Cause:** Every `/api/*` route in Project 01 (`web_app.py`) and Project 06 (`web_app.py`) enforces `Depends(require_api_key)`, which inspects the `X-API-Key` HTTP request header. While the dashboard's JavaScript `fetch()` calls include `headers: {'X-API-Key': ...}`, clicking a plain HTML `<a href="/api/export/pdf" target="_blank">` link causes the browser to send a standard navigation `GET` request without custom headers.
   - **Solution:** Download protected statements or exports using `curl` with the `-H` header flag (or generate the PDF directly via `python main.py --demo`):
     ```bash
     curl -H "X-API-Key: local-bank-demo-key" http://127.0.0.1:8000/api/statement/ACC-1001
     curl -H "X-API-Key: local-student-demo-key" http://127.0.0.1:8000/api/export/csv
     curl -H "X-API-Key: local-student-demo-key" http://127.0.0.1:8000/api/export/pdf -o student_report.pdf
     ```
2. **`SECURITY SCAN FAILED: ... Committed SQLite database file` or `.env secret file` after running apps locally:**
   - **Cause:** `scripts/security_scan.py` checks for `.env`, `.env.local`, `qr.jpeg`, and any Git-tracked `.db`/`.sqlite`/`.sqlite3` files.
   - **Solution:** Keep `.db` files untracked (covered by `.gitignore`) and never `git add -f *.db` or create a `.env` file when running `python scripts/security_scan.py`. If you created a `.env` file for local MySQL testing, remove or move it outside the repository before running `security_scan.py`.
3. **`ImportError: cannot import name 'BettingGameEngine' from 'src.engine'` when running `python main.py --gui` in Project 05:**
   - **Cause:** In v2.0.0, `projects/05-even-odd-number-betting-game/src/engine.py` upgraded `BettingGameEngine` to `GameService`, whereas `src/gui.py` retained the v1 import (`Discrepancy D-03`).
   - **Solution:** Use the upgraded FastAPI browser arcade (`uvicorn web_app:app --reload`) or CLI (`python main.py --demo`), or update `src/gui.py` to instantiate `GameService(":memory:")` and call `engine.play_round("Player", "even_odd", choice, bet)`.
4. **`AccountLockedError: Account ACC-1001 is locked after 3 failed login attempts` in Project 01:**
   - **Cause:** Three consecutive failed PIN attempts permanently set `is_locked = 1` on that account in `data/banking.db`.
   - **Solution:** To reset the local demo database, stop Uvicorn, delete `projects/01-oop-banking-system/data/banking.db`, and restart `uvicorn web_app:app --reload` (which automatically recreates and seeds a clean database).
5. **`TclError: no display name and no $DISPLAY environment variable` when running `--gui` in Project 05 or 06:**
   - **Cause:** Tkinter (`src/gui.py`) requires a graphical desktop window server (X11/Wayland on Linux, or native macOS/Windows desktop) and cannot open a window inside a headless SSH or container session.
   - **Solution:** Run the headless CLI (`python main.py --demo`) or FastAPI web application (`uvicorn web_app:app --reload`) instead.
6. **Port `8000` or `8501` already in use when launching multiple projects:**
   - **Cause:** Previous `uvicorn` (`8000`) or `streamlit` (`8501`) process is still running.
   - **Solution:** Stop the previous server with `Ctrl+C` or pass a custom port (`uvicorn web_app:app --port 8001` or `streamlit run app.py --server.port 8502`).

## 18. CI/CD and Deployment

### 18.1 GitHub Actions Continuous Integration (`.github/workflows/ci.yml`)

 defines the `Python Mini-Projects CI` workflow triggered on every `push` and `pull_request` to the `main` branch. It runs on `ubuntu-latest` across a 2-version matrix (`python-version: ["3.11", "3.12"]`) and executes six sequential steps:

```mermaid
flowchart LR
    TRIG["Push / PR to main"] --> CO["1. actions/checkout@v4"]
    CO --> PY["2. actions/setup-python@v5<br/>Matrix: Python 3.11 & 3.12"]
    PY --> PIP["3. pip install -r requirements.txt"]
    PIP --> COMP["4. python -m compileall -q projects scripts"]
    COMP --> RUFF["5. ruff check projects scripts"]
    RUFF --> SEC["6. python scripts/security_scan.py<br/>(0 findings across all files)"]
    SEC --> TEST["7. python scripts/run_all_tests.py<br/>(11/11 projects · 35/35 tests)"]
```

### 18.2 Local Demonstration vs. Public Cloud Deployment

As documented in  and , the 11 projects fall into three distinct deployment classifications:

| Deployment Classification | Projects | Recommended Hosting Target | Architectural & Security Rationale |
| :--- | :---: | :--- | :--- |
| **Strictly Local Educational Demonstrations (Do Not Deploy Publicly Without Hardening)** | **01** (Banking), **06** (Student Portal) | Local developer workstation (`127.0.0.1`) | Both apps manage sensitive domain models (financial accounts/PINs and student PII/grades) and use a static demo `X-API-Key` embedded in the client HTML. Public internet deployment would require replacing static API keys with OAuth2/JWT or signed `HttpOnly` session cookies, enforcing HTTPS/TLS, adding rate limiting, and escaping `.innerHTML` renders. |
| **Local-Only Filesystem Utility** | **02** (CLI File Manager) | Local developer workstation (`main.py` / local `web_app.py`) | Directly inspects, renames, deletes, and archives files on the host machine's filesystem. |
| **Local Simulators / Optional Demo Containers** | **03** (Ride-Sharing), **04** (Restaurant POS), **05** (Arcade Game) | Local workstation (or ephemeral single-user demo container) | Uses unauthenticated local SQLite databases (`data/*.db`) shared across requests; Project 04 generates demonstration `upi://pay` URIs only. |
| **Cloud-Deployable Read-Only Analytics & ML Dashboards** | **07** (NBA), **08** (Airlines), **09** (Solar), **10** (Crop), **11** (Mall) | **Streamlit Community Cloud** or **Hugging Face Spaces** | Read-only analytical and ML inference dashboards operating on public educational CSV datasets with zero user accounts or mutable databases. Launch command: `streamlit run app.py --server.port ${PORT:-8501} --server.address 0.0.0.0`. |

## 19. Repository-Wide Technical Reference

### 19.1 Technology Usage Matrix

Legend: **`●` Primary / Core Dependency** · **`◐` Optional / Fallback Dependency** · **`—` Not Used**

| Technology / Library | P01 Bank | P02 File | P03 Ride | P04 POS | P05 Game | P06 Student | P07 NBA | P08 Airline | P09 Solar | P10 Crop | P11 Mall |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Python 3.11+ Stdlib** | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| **FastAPI & Uvicorn** | ● | ◐ | ● | ● | ● | ● | — | — | — | — | — |
| **Pydantic (`BaseModel`)** | ● | — | ● | ● | ● | ● | — | — | — | — | — |
| **Streamlit** | — | — | — | — | — | — | ● | ● | ● | ● | ● |
| **Tkinter (`src/gui.py`)** | — | — | — | — | ◐ | ◐ | — | — | — | — | — |
| **SQLite (`sqlite3`)** | ● | — | ● | ● | ● | ● | — | — | — | — | — |
| **MySQL (`mysql.connector`)** | — | — | — | — | — | ◐ | — | — | — | — | — |
| **`decimal.Decimal`** | ● | — | — | ● | — | — | — | — | — | — | — |
| **`hashlib` / `hmac` / `secrets`** | ● | ● | — | — | — | ● | — | — | — | — | — |
| **`zipfile` / `shutil`** | — | ● | — | — | — | ● | — | — | — | — | — |
| **ReportLab (PDF)** | — | — | — | — | — | ● | — | — | — | — | — |
| **`qrcode` & `Pillow`** | — | — | — | ◐ | — | — | — | — | — | — | — |
| **Pandas** | — | — | — | — | — | — | ● | ● | ● | ● | ● |
| **NumPy** | — | — | — | — | — | — | ◐ | ◐ | ● | ● | ● |
| **Matplotlib & Seaborn** | — | — | — | — | — | — | ● | ● | ● | ● | ● |
| **`scikit-learn`** | — | — | — | — | — | — | — | — | ● | ● | ● |
| **Pure-NumPy ML Fallback** | — | — | — | — | — | — | — | — | ● | ● | ● |
| **`unittest` / `pytest`** | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |

### 19.2 Master Project Comparison Table

| No. | Project Name | Category | Interfaces | Core Classes & Functions (`src/`) | Database / Dataset | Unit Tests | Primary Learning Outcomes |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **01** |  | Standalone / Transactional Web App | FastAPI + CLI | `BankingService`, `AccountRecord`, `TransactionRecord`, `to_money`, `AuthenticationError`, `AccountLockedError`, `InsufficientFundsError` | SQLite (`accounts`, `transactions`) | 9 | `Decimal` money math, PBKDF2-HMAC-SHA256 + legacy migration, 3-attempt lockout, atomic transfers, `X-API-Key` |
| **02** |  | CLI Utility + Web Explorer | CLI-First + FastAPI | `WorkspaceFileManager`, `FileInfo`, `categorize_extension`, `_safe_path` | Filesystem + `operations.jsonl` + `.zip` | 5 | `Path.resolve()` traversal sandboxing, SHA-256 duplicate detection, `--dry-run` batch rename, Zip Slip safety |
| **03** |  | Standalone / Operations Web App | FastAPI + CLI | `RidePlatform`, `RideRecord`, `mask_phone`, `estimate_fare`, `VEHICLE_RATES`, `VALID_TRANSITIONS` | SQLite (`riders`, `drivers`, `rides`) | 3 | Finite state machine transitions, driver dispatch & availability release, PII phone masking, SQL `LEFT JOIN` analytics |
| **04** |  | POS Web App + CLI | FastAPI + CLI | `RestaurantPOS`, `BillBreakdown`, `build_upi_uri`, `mask_card_number`, `INITIAL_MENU` | SQLite (`menu_items`, `orders`) | 4 | `Decimal` GST/coupon math, live stock deduction, JSON line-item persistence, safe env-configured UPI URIs |
| **05** |  | Browser Game + CLI + Desktop | FastAPI + CLI + Tkinter | `GameService`, `RoundResult`, `DIFFICULTY_START_BALANCE` | SQLite (`players`, `rounds`) | 3 | Instance-seeded `random.Random(seed)`, multi-mode payout engine, streak & achievement badges, UI decoupling |
| **06** |  | Multi-Backend DB Web App | FastAPI + CLI + Tkinter | `StudentDatabase`, `Student`, `validate_student`, `launch_gui` | SQLite (default) + optional MySQL (`students`, `courses`, `attendance`, `grades`) | 3 | SQLite/MySQL dialect abstraction (`?` vs. `%s`), parameterized CRUD, CSV import/export, ReportLab PDF reports |
| **07** |  | Data Analysis (EDA) | Streamlit + CLI | `load_nba_data`, `clean_nba_data`, `generate_visualizations`, `run_pipeline` | `data/nba.csv` ($458 \times 9 \to 457$ clean) | 2 | Null auditing (`104 -> 0`), mean salary imputation without chained-assignment warnings, Seaborn `hue=` plots |
| **08** |  | Data Analysis (EDA) | Streamlit + CLI | `load_airlines_data`, `compute_summary`, `generate_visualizations`, `run_pipeline`, `DELAY_CAUSE_COLS` | `data/airlines.csv` ($4,408 \times 24$, 52.4M flights) | 2 | Portable relative paths, volume-weighted delay rates (`20.19%`), FAA delay-cause aggregation, time-series trends |
| **09** |  | ML (Regression) | Streamlit + CLI | `SolarPowerPredictor`, `_regression_metrics`, `NumpyLinearRegression`, `NumpyRidgeRegression`, `NumpyStandardScaler` | `data/solarpowergeneration.csv` ($4,213 \times 21$) | 1 | Leakage-free scaling, multi-model comparison (Linear/Ridge/RF), standardized coefficients, residual diagnostics, OLS fallback |
| **10** |  | ML (22-Class Classification) | Streamlit + CLI | `CropRecommender`, `_classification_metrics`, `NumpyDecisionTreeClassifier`, `stratified_split` | `data/Crop_recommendation.csv` ($2,200 \times 8$, 22 crops) | 2 | Stratified splitting, fixing train/serve scaling skew, Macro F1 (`0.9932`), $22 \times 22$ confusion matrix, CART Gini fallback |
| **11** |  | ML (Clustering) | Streamlit + CLI | `run_segmentation`, `NumpyKMeans`, `compute_silhouette_score`, `NumpyStandardScaler` | `data/Mall_Customers.csv` ($200 \times 5$) | 1 | Deterministic `random_state=42`, Elbow inertia + Silhouette evaluation ($K=2..11$), quantitative cluster profiles, k-means++ |

### 19.3 File Navigation Reference

Use this quick-lookup index to jump directly to key implementation files across the repository:

| Functional Area | Exact Repository File Path | Key Identifiers / Responsibility |
| :--- | :--- | :--- |
| **CI & Quality Automation** |  | `lint-and-test` job (`python-version: ["3.11", "3.12"]`) |
| **Test Suite Runner** |  | `main()` — runs all 11 project test suites via `pytest` or `unittest` |
| **Security & Privacy Scanner** |  | `PATTERNS`, `scan_lines()`, `scan_notebook()`, `main()` — audits 146+ files |
| **Linter & Pytest Config** |  | `[tool.ruff]`, `[tool.ruff.lint]`, `[tool.pytest.ini_options]` |
| **Consolidated Dependencies** |  | Root dependency manifest for all 11 projects + `pytest` and `ruff` |
| **Banking Domain & PBKDF2** |  | `BankingService`, `AccountRecord`, `TransactionRecord`, `to_money()` |
| **File Manager & Sandboxing** |  | `WorkspaceFileManager`, `FileInfo`, `_safe_path()`, `find_duplicates()` |
| **Ride Dispatch & State Machine** |  | `RidePlatform`, `RideRecord`, `mask_phone()`, `estimate_fare()` |
| **POS Billing & Demo UPI** |  | `RestaurantPOS`, `BillBreakdown`, `build_upi_uri()`, `mask_card_number()` |
| **Arcade Game Engine** |  | `GameService`, `RoundResult`, `play_round()`, `leaderboard()` |
| **Student SQLite/MySQL & PDF** |  | `StudentDatabase`, `Student`, `validate_student()`, `generate_pdf_report()` |
| **NBA Data Cleaning & Charts** |  | `load_nba_data()`, `clean_nba_data()`, `generate_visualizations()` |
| **Airline Delay EDA & Charts** |  | `load_airlines_data()`, `compute_summary()`, `generate_visualizations()` |
| **Solar Regression & OLS Fallback** |  &  | `SolarPowerPredictor`, `NumpyLinearRegression`, `NumpyRidgeRegression` |
| **Crop Classifier & CART Fallback** |  &  | `CropRecommender`, `NumpyDecisionTreeClassifier`, `stratified_split()` |
| **Mall K-Means & Silhouette** |  &  | `run_segmentation()`, `NumpyKMeans`, `compute_silhouette_score()` |

### 19.4 Consolidated Command Reference

```bash
# ==============================================================================
# 1. ENVIRONMENT SETUP & DEPENDENCY INSTALLATION
# ==============================================================================
python3 -m venv .venv
source .venv/bin/activate                  # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

# ==============================================================================
# 2. REPOSITORY-WIDE VERIFICATION, COMPILATION, LINTING & SECURITY SCANNING
# ==============================================================================
python -m compileall -q projects scripts   # Verify zero syntax/compilation errors
python scripts/security_scan.py            # Audit all 146+ files for secrets/PII/artifacts
python scripts/run_all_tests.py            # Run all 11 project test suites (35 unit tests)
ruff check projects scripts                # Run Ruff linter (E, F, W, I, B rules)

# ==============================================================================
# 3. RUNNING AN INDIVIDUAL PROJECT'S TEST SUITE
# ==============================================================================
(cd projects/01-oop-banking-system && pytest -v)
# Or without pytest installed:
(cd projects/01-oop-banking-system && python -m unittest discover -s tests -v)

# ==============================================================================
# 4. HEADLESS CLI / BATCH PIPELINE EXECUTION (ALL 11 PROJECTS)
# ==============================================================================
(cd projects/01-oop-banking-system               && python main.py --demo)
(cd projects/02-cli-file-manager                 && python main.py --demo)
(cd projects/03-ride-sharing-oop-system          && python main.py --demo)
(cd projects/04-restaurant-billing-and-qr-payment && python main.py --demo)
(cd projects/05-even-odd-number-betting-game     && python main.py --demo)
(cd projects/06-student-database-manager         && python main.py --demo)
(cd projects/07-nba-player-data-analysis         && python main.py)
(cd projects/08-airline-flight-delay-analysis    && python main.py)
(cd projects/09-solar-power-generation-prediction && python main.py)
(cd projects/10-crop-recommendation-system       && python main.py)
(cd projects/11-mall-customer-segmentation       && python main.py)

# ==============================================================================
# 5. INTERACTIVE WEB & DASHBOARD EXECUTION (FASTAPI & STREAMLIT)
# ==============================================================================
# FastAPI Web Dashboards (Projects 01–06 on http://127.0.0.1:8000)
(cd projects/01-oop-banking-system               && uvicorn web_app:app --reload)
(cd projects/02-cli-file-manager                 && uvicorn web_app:app --reload)
(cd projects/03-ride-sharing-oop-system          && uvicorn web_app:app --reload)
(cd projects/04-restaurant-billing-and-qr-payment && uvicorn web_app:app --reload)
(cd projects/05-even-odd-number-betting-game     && uvicorn web_app:app --reload)
(cd projects/06-student-database-manager         && uvicorn web_app:app --reload)

# Streamlit Analytics & ML Dashboards (Projects 07–11 on http://127.0.0.1:8501)
(cd projects/07-nba-player-data-analysis         && streamlit run app.py)
(cd projects/08-airline-flight-delay-analysis    && streamlit run app.py)
(cd projects/09-solar-power-generation-prediction && streamlit run app.py)
(cd projects/10-crop-recommendation-system       && streamlit run app.py)
(cd projects/11-mall-customer-segmentation       && streamlit run app.py)
```

### 19.5 Consolidated Architecture Diagrams

The six core architectural views required for repository review are located in the following sections of this guide (cross-referenced to avoid duplication):
1. **Repository Structure & Subsystem Map:** [Section 5.1 (`Monorepo Subsystem Relationships`)](#51-monorepo-subsystem-relationships) and [Section 9.4 (`Traceability Map: Archive to Standalone Projects`)](#94-traceability-map-archive-to-standalone-projects).
2. **Application & Domain Architecture:** [Section 8.1.5 (Project 01 Banking)](#815-architecture), [Section 8.2.5 (Project 02 File Manager)](#825-architecture), [Section 8.3.5 (Project 03 Ride State Machine)](#835-architecture), [Section 8.4.5 (Project 04 POS)](#845-architecture), [Section 8.5.5 (Project 05 Arcade)](#855-architecture), and [Section 8.6.5 (Project 06 Dual-Backend Student Portal)](#865-architecture).
3. **Backend Request Flow:** [Section 12.3 (`FastAPI Application Design, Pydantic Models, and REST Patterns` Sequence Diagram)](#123-fastapi-application-design-pydantic-models-and-rest-patterns).
4. **Database Interactions & ER Schemas:** [Section 8.1.9 (`accounts` / `transactions`)](#819-database-documentation), [Section 8.3.9 (`riders` / `drivers` / `rides`)](#839-database-documentation), and [Section 8.6.9 (`students` / `courses` / `attendance` / `grades`)](#869-database-documentation).
5. **Data-Science & Machine-Learning Workflows:** [Section 8.7.5 (NBA EDA)](#875-architecture), [Section 8.8.5 (Airline Delays EDA)](#885-architecture), [Section 8.9.5 (Solar Dual-Backend Regression)](#895-architecture), [Section 8.10.5 (Crop Stratified Classification)](#8105-architecture), [Section 8.11.5 (Mall K-Means Clustering)](#8115-architecture), and [Section 11.1 (`End-to-End Analytical & ML Pipeline Architecture`)](#111-end-to-end-analytical--ml-pipeline-architecture).
6. **Testing and CI/CD Pipeline:** [Section 18.1 (`GitHub Actions Continuous Integration`)](#181-github-actions-continuous-integration-githubworkflowsciyml).

## 20. Technical Portfolio and Learning Outcomes

This repository demonstrates practical, verifiable proficiency across 16 software engineering and data science competency domains:

1. **Python Fundamentals:** Type annotations (`from __future__ import annotations`, union types), `decimal.Decimal` monetary quantization (`ROUND_HALF_UP`), string formatting, comprehensions, generator expressions, context managers (`__enter__`/`__exit__`), and custom exception hierarchies.
2. **Object-Oriented Programming (OOP):** Domain service encapsulation (`BankingService`, `WorkspaceFileManager`, `RidePlatform`, `RestaurantPOS`, `GameService`, `StudentDatabase`), frozen dataclasses (`@dataclass(frozen=True)`), inheritance (`User -> Rider/Driver`, `BaseModel`, `TestCase`), and duck-typed estimator polymorphism (`scikit-learn` vs. `Numpy*` fallbacks).
3. **Application Development:** Multi-interface architecture pairing headless scriptable CLI entry points (`main.py` with `argparse`) alongside browser UIs (`web_app.py`, `app.py`) and desktop forms (`src/gui.py`).
4. **Backend Development:** Service-layer transaction coordination, environment-variable configuration (`os.getenv`, `.env.example`), JSONL operational logging, and programmatic ReportLab PDF report generation.
5. **REST APIs (FastAPI):** Route design (`GET`, `POST`), Pydantic payload validation, custom response types (`HTMLResponse`, `PlainTextResponse`, `FileResponse`), dependency injection (`Depends(require_api_key)`), and structured HTTP error translation (`400`, `401`, `404`, `422`).
6. **Database Management:** Embedded SQLite lifecycle management (auto-schema initialization, deterministic demo seeding, `:memory:` test isolation, file backup via `shutil.copy2`), plus optional MySQL client-server connectivity (`mysql-connector-python`) and SQLite/MySQL dialect abstraction.
7. **SQL:** DDL table definitions (`PRIMARY KEY`, `AUTOINCREMENT`/`AUTO_INCREMENT`, `UNIQUE`, `FOREIGN KEY`), parameterized DML (`?` and `%s`), multi-table `JOIN` and `LEFT JOIN` queries, and conditional aggregations (`COUNT(CASE WHEN ... END)`, `COALESCE`, `AVG`, `ROUND`, `GROUP BY`).
8. **File-System Automation:** Cross-platform `pathlib.Path` traversal, directory categorization, SHA-256 content duplicate detection, `--dry-run` batch file renaming, binary-safe UTF-8 text previewing, and `zipfile` compression/extraction.
9. **Data Analysis (Pandas):** Auditing raw CSV schemas, resolving trailing blank rows (`dropna(how="all")`) and partial nulls (`fillna`), eliminating Pandas 2.x Copy-on-Write chained-assignment warnings, and computing volume-weighted operational metrics across multi-million-flight datasets.
10. **Data Visualization (Matplotlib & Seaborn):** Headless batch rendering (`matplotlib.use("Agg")`) of 15 publication-clean 150-DPI charts (bar charts, boxplots, histograms/KDE, residual diagnostic plots, feature correlation heatmaps, $22 \times 22$ confusion matrices, and Elbow/Silhouette curves) compliant with Seaborn 0.13/0.14+ (`hue=` explicit bindings).
11. **Machine Learning (Supervised & Unsupervised):** Leakage-free train/test scaling (`StandardScaler`), multi-model regression comparison (Linear vs. Ridge vs. Random Forest), stratified 22-class CART Decision Tree classification, K-Means++ clustering with Silhouette evaluation, and pure-NumPy mathematical fallback implementations (`np.linalg.lstsq`, `np.linalg.solve`, Gini impurity recursion, Lloyd's K-Means++).
12. **Software Testing:** 35 isolated unit tests across 11 suites compatible with both `pytest` and `unittest`, using `:memory:` databases, `tempfile.TemporaryDirectory` sandboxes, and seeded RNGs (`seed=42`).
13. **Application Security & Privacy Engineering:** PBKDF2-HMAC-SHA256 (`260,000` iterations) with transparent legacy hash migration, constant-time `hmac.compare_digest` checks, 3-strike lockout, `_safe_path()` path traversal & Zip Slip protection, PII masking (`mask_phone`, `mask_card_number`), historical notebook sanitization, and an automated 8-rule repository security scanner (`scripts/security_scan.py`).
14. **Git and GitHub Governance:** Strategic `.gitignore` rules blocking `.env`, `*.db`, and quarantined assets (`qr.jpeg`), paired with `git ls-files` verification in `security_scan.py`.
15. **Documentation Engineering:** Traceability indexes (`PROJECT_AUDIT.md`, `PROJECT_INDEX.md`), readiness reports (`GITHUB_READINESS_REPORT.md`, `FILE_CHANGE_REPORT.md`), and honest disclosure of scope and security boundaries (`SECURITY.md`, `DEPLOYMENT.md`).
16. **Development & CI/CD Workflows:** Consolidated `requirements.txt`, centralized `pyproject.toml` (`ruff` + `pytest`), and automated multi-version GitHub Actions CI (`.github/workflows/ci.yml` on Python 3.11 and 3.12).

## 21. Interview Preparation

### 21.1 Repository-Level Architectural Questions

1. **Q: Walk me through the overall architecture of `Python-Mini-Projects` and how it evolved.**
   - **A:** The repository started as a raw 22-file practice archive (`Python.zip`) containing 9 coursework notebooks, 3 scripts, and 7 CSV datasets. Rather than publishing messy multi-topic notebooks directly, I audited every cell (`PROJECT_AUDIT.md`), preserved the sanitized historical files in `learning-archive/`, isolated 2 unused datasets in `shared-resources/unassigned-datasets/`, and extracted 11 self-contained applications under `projects/`. In `v2.0.0`, I upgraded every project to a clean 3-layer architecture: pure domain/persistence or ML logic in `src/`, dual interfaces (`main.py` CLI plus FastAPI `web_app.py` for Projects 01–06 or Streamlit `app.py` for Projects 07–11), and isolated `unittest`/`pytest` suites in `tests/`.
2. **Q: Why are the 11 projects kept completely independent without a shared internal Python utility package?**
   - **A:** In a portfolio and learning monorepo, coupling all 11 projects to a shared `common/` package makes it difficult for a reviewer or learner to copy or deploy a single project (like Project 09 Solar Regression on Streamlit Cloud) on its own. By giving each project its own `src/`, `tests/`, and `requirements.txt`, any single folder under `projects/` is 100% standalone, while root `requirements.txt`, `pyproject.toml`, `scripts/run_all_tests.py`, and `scripts/security_scan.py` provide unified quality governance across the monorepo.
3. **Q: How does `scripts/run_all_tests.py` execute all 11 test suites, and why does it run each project in a separate subprocess?**
   - **A:** Multiple projects define modules with identical top-level names (`src/analysis.py` in Projects 07 and 08; `src/model.py` in Projects 09, 10, and 11; `web_app.py` in Projects 01–06). Running all tests in one Python interpreter process would cause `sys.modules["src"]` and `sys.modules["web_app"]` caching collisions. `scripts/run_all_tests.py` iterates over each project directory and runs `python -m pytest -q` (or `python -m unittest discover -s tests -v` if `pytest` is absent) in a dedicated subprocess with `cwd=str(pdir)`.
4. **Q: Why did you implement pure-NumPy fallback estimators (`fallback_ols.py`, `fallback_tree.py`, `fallback_kmeans.py`) in Projects 09, 10, and 11?**
   - **A:** serves two purposes: first, it proves mathematical understanding of Ordinary Least Squares (`np.linalg.lstsq`), L2-regularized Ridge normal equations (`np.linalg.solve`), CART Gini impurity decision trees, and k-means++ clustering with Silhouette Scores beyond calling black-box library methods. Second, it allows the test suite and batch pipelines to run and pass in restricted or offline Python sandboxes where `scikit-learn` is not pre-installed, while explicitly recording `"backend": "numpy-*-fallback"` vs. `"scikit-learn"` in the output JSON so results are never misrepresented.
5. **Q: What security and privacy risks did you uncover in the historical notebooks, and how do you prevent regressions?**
   - **A:** During the audit of `Python.zip`, I found a personal UPI QR code image (`qr.jpeg`), realistic phone numbers in `Oops.ipynb` and `sql.ipynb`, a hardcoded MySQL password in `sql.ipynb`, and local Windows user paths (`<LOCAL_USER_DIR>/...`) in `Panda.ipynb` and `ML.ipynb`. I removed `qr.jpeg` and quarantined it in `.gitignore`, sanitized all notebooks (both source cells and saved outputs) and demo seeds with safe placeholders (`000000xxxx`, `demo-restaurant@upi`, `os.getenv("DB_PASSWORD")`), removed all 11 binary `.db` files from Git, and wrote `scripts/security_scan.py`—which runs in GitHub Actions CI across all 146+ files (including `.ipynb` cell outputs) to block any future regressions.
6. **Q: If you were taking Projects 01 and 06 from local educational demos to production deployments, what would you change first?**
   - **A:** First, I would remove the demo `X-API-Key` token from the client-side HTML JavaScript and implement proper user authentication (OAuth2 / JWT or server-side signed `HttpOnly` session cookies) behind HTTPS/TLS. Second, I would replace `.innerHTML` template string rendering in the frontend with `.textContent` or DOM escaping to prevent XSS. Third, in Project 06 I would refactor `list_students()` to eliminate the $N+1$ query loop using a single SQL `LEFT JOIN` aggregation and migrate from local SQLite to a managed PostgreSQL or MySQL instance with connection pooling.

### 21.2 Project-Specific Technical Q&A Summary

Each project chapter in Section 8 includes dedicated beginner, intermediate, and architecture/security interview questions grounded in its implementation. Use the table below to jump directly to any project's interview Q&A section alongside an additional cross-cutting implementation question per project:

| Project | Direct Link to Project Q&A | Additional Implementation-Specific Interview Question & Verified Answer |
| :--- | :--- | :--- |
| **01 Banking** | [Section 8.1.16](#8116-interview-preparation-project-01) | **Q: How does `BankingService.transfer()` ensure money is never lost or duplicated if an error occurs mid-transfer?**<br/>**A:** Both `UPDATE accounts SET balance = ?` queries and both `_record_tx()` inserts (`TRANSFER_OUT` and `TRANSFER_IN`) execute inside a single `with self._conn:` context manager block after all validation checks pass; SQLite commits all four statements atomically or rolls back the entire transaction on error. |
| **02 File Manager** | [Section 8.2.16](#8216-interview-preparation-project-02) | **Q: Why does `preview_text()` slice `target.read_bytes()[:16384]` and check `if b"\x00" in raw:` before decoding UTF-8?**<br/>**A:** Reading at most 16 KB prevents a multi-gigabyte file from exhausting memory during a quick preview, and checking for null bytes (`0x00`) reliably detects compiled binaries, images, or archives before attempting UTF-8 text decoding. |
| **03 Ride-Sharing** | [Section 8.3.16](#8316-interview-preparation-project-03) | **Q: How does `list_drivers()` calculate per-driver revenue without counting cancelled or in-progress rides?**<br/>**A:** It uses conditional SQL aggregation inside a `LEFT JOIN`: `COALESCE(SUM(CASE WHEN r.status = 'COMPLETED' THEN r.fare ELSE 0 END), 0) AS revenue`, ensuring drivers with zero completed rides return `0` instead of `NULL`. |
| **04 Restaurant POS** | [Section 8.4.16](#8416-interview-preparation-project-04) | **Q: How are multi-item order carts stored in SQLite in `RestaurantPOS`?**<br/>**A:** `place_order()` normalizes each cart item into a dictionary `{"name": ..., "qty": ..., "unit_price": ..., "line_total": ...}`, serializes the list with `json.dumps()` into `orders.items_json`, and `get_order()` deserializes `json.loads(d.pop("items_json"))` back into `d["items"]`. |
| **05 Arcade Game** | [Section 8.5.16](#8516-interview-preparation-project-05) | **Q: How are player achievements persisted and evaluated without creating a separate achievements join table?**<br/>**A:** `players.achievements_json` stores a JSON array string (default `'[]'`). On each `play_round()`, `GameService` evaluates 4 boolean tuples (`First Win`, `Hot Streak x3`, `High Roller`, `Bullseye 10x`), appends newly met titles not already in `achievements`, and writes `json.dumps(achievements)` back to the player row. |
| **06 Student Portal** | [Section 8.6.16](#8616-interview-preparation-project-06) | **Q: How does `StudentDatabase.generate_pdf_report()` handle pagination when the student list exceeds one page?**<br/>**A:** It tracks the vertical cursor `y` starting at `690` points on a `letter` canvas (`792` pt high), decrements `y -= 16` after each student line, and checks `if y < 60: c.showPage(); y = 740` to start a new PDF page automatically. |
| **07 NBA Analysis** | [Section 8.7.16](#8716-interview-preparation-project-07) | **Q: Why did Seaborn 0.13/0.14 emit `FutureWarning`s on `sns.barplot(x=..., y=..., palette=...)`, and how was it fixed?**<br/>**A:** Seaborn 0.14+ deprecated passing `palette` without assigning `hue`. In `projects/07/src/analysis.py` and `app.py`, all 4 calls were updated to bind `hue` explicitly to the categorical axis variable (`hue=team_payroll.index` or `hue="Position"`) with `legend=False`. |
| **08 Airline Delays** | [Section 8.8.16](#8816-interview-preparation-project-08) | **Q: Which FAA delay category caused the most delayed flights across the 2003–2016 dataset?**<br/>**A:** Per `outputs/airlines_summary.json`, **National Aviation System (NAS)** caused the highest number of delayed flights (`4,207,790`), followed by **Late Aircraft** (`3,478,260`), **Carrier** (`2,532,980`), **Weather** (`344,780`), and **Security** (`24,577`). |
| **09 Solar Regression** | [Section 8.9.16](#8916-interview-preparation-project-09) | **Q: Why is the intercept excluded from L2 regularization in `NumpyRidgeRegression`?**<br/>**A:** Penalizing the intercept would shrink predictions toward zero even when all features are at their mean values. `NumpyRidgeRegression.fit()` sets `self.intercept_ = float(np.mean(y))` and solves $(X^T X + \alpha I)\beta = X^T (y - \bar{y})$ on centered target values. |
| **10 Crop Classifier** | [Section 8.10.16](#81016-interview-preparation-project-10) | **Q: How does `NumpyDecisionTreeClassifier._best_split()` keep threshold search fast on continuous features?**<br/>**A:** For each feature, it sorts values once (`np.argsort`), finds indices where adjacent sorted values differ (`x_sorted[1:] != x_sorted[:-1]`), and if more than 64 candidate split points exist, subsamples up to 64 evenly spaced quantile thresholds (`candidates[::step]`). |
| **11 Mall Clustering** | [Section 8.11.16](#81116-interview-preparation-project-11) | **Q: Why does `NumpyKMeans` use `k-means++` initialization (`_init_plusplus`) with `n_init=10` restarts instead of picking $K$ random points once?**<br/>**A:** Standard random initialization can pick initial centroids close together, converging to poor local minima. `k-means++` spreads initial centroids by sampling each new center with probability proportional to squared distance $D(x)^2$ from existing centers, and running `n_init=10` independent restarts selects the run with the lowest final inertia (`168.25` at $K=5$). |

## 22. Limitations and Future Improvements

### 22.1 Existing Repository Limitations (Verified in Source)

1. **Offline Sandbox Environment Constraints:** As disclosed in  and [GITHUB\_READINESS\_REPORT.md](docs/GITHUB_READINESS_REPORT.md), the offline verification sandbox does not pre-install `pytest`, `ruff`, `streamlit`, `scikit-learn`, `qrcode`, `mysql-connector-python`, or a graphical display server for `tkinter`. All 11 projects and 35 tests pass using Python's built-in `unittest` runner and the verified NumPy ML fallbacks (`numpy-ols-fallback`, `numpy-cart-fallback`, `numpy-kmeans-fallback`), while `pytest`, `ruff`, and `scikit-learn` run automatically in GitHub Actions CI (`.github/workflows/ci.yml`).
2. **Local Demonstration Authentication Scope (Projects 01 & 06):** The `X-API-Key` header guards in Projects 01 and 06 use static demo tokens embedded in the single-page HTML JS, and the HTML `<a href>` download links for account statements (`/api/statement/{acc}`) and student CSV/PDF exports (`/api/export/csv`, `/api/export/pdf`) require passing `X-API-Key` via `curl` or JS `fetch()` (`Discrepancy D-04`).
3. **Legacy Tkinter Wrapper Drift in Project 05 (`Discrepancy D-03`):** `projects/05-even-odd-number-betting-game/src/gui.py` imports the v1 class name `BettingGameEngine` instead of v2 `GameService`.
4. **Documentation Version Drift in v1 Showcase Files (`Discrepancies D-01, D-02, D-08`):** `LINKEDIN_PROJECT_DESCRIPTIONS.md` and `PROJECT_INDEX.md` describe the Phase 1 (v1) CLI extraction prior to the v2.0.0 FastAPI/Streamlit/SQLite transformation, and `projects/01/README.md` (`7/7`) and `projects/06/README.md` (`2/2`) list test counts from before the Part 2 security tests were added (`9/9` and `3/3`).
5. **No Open-Source License Selected Yet:** As stated in , no license file is currently present; all rights are reserved by the author until a license is explicitly chosen.

### 22.2 Proposed Future Engineering Enhancements

1. **FastAPI `TestClient` Integration Tests (Projects 01–06):** Add HTTP-level integration tests using `fastapi.testclient.TestClient` to exercise every `@app.get` and `@app.post` endpoint, status code (`200`, `400`, `401`, `404`, `422`), and response schema directly.
2. **Authenticated JS Blob Downloads & XSS Escaping (Projects 01–06):** Replace `<a href="/api/export/...">` links in Projects 01 and 06 with JavaScript `fetch()` handlers that attach `X-API-Key` and trigger a browser `Blob` download, and sanitize dynamic values before DOM insertion.
3. **Update Project 05 `src/gui.py` to `GameService`:** Refactor `projects/05-even-odd-number-betting-game/src/gui.py` to call `GameService(":memory:").play_round("DesktopPlayer", "even_odd", choice, bet)`.
4. **Eliminate $N+1$ Query in Project 06 `list_students()`:** Combine student listing, mean grade score, and attendance percentage into a single SQL query using `LEFT JOIN` and `GROUP BY`.
5. **Future Projects from Unassigned Datasets:** Develop dedicated notebooks and standalone projects for  (mixed categorical/numerical regression pipeline) and  (time-series waste and recycling analytics) once original coursework notebooks are authored for them.

## 23. Glossary

| Term / Acronym | Definition in the Context of This Repository |
| :--- | :--- |
| **APY (Annual Percentage Yield)** | Annual interest rate applied to bank accounts in Project 01 (`4.5%` / `0.045` for `SAVINGS`, `0.5%` / `0.005` for `CHECKING`), divided by `12` in `apply_monthly_interest()`. |
| **CART (Classification and Regression Trees)** | Decision tree algorithm used in Project 10 (`DecisionTreeClassifier` and `NumpyDecisionTreeClassifier`) that recursively splits features to minimize Gini impurity. |
| **Constant-Time Comparison (`hmac.compare_digest`)** | Cryptographic string/byte comparison function used in Projects 01 and 06 that takes the same execution time regardless of where two strings differ, preventing timing side-channel attacks. |
| **Copy-on-Write (CoW) / Chained Assignment** | Pandas data-mutation rule addressed in Project 07 (`clean_nba_data()`) by creating an explicit `.copy()` and assigning `cleaned["Salary"] = cleaned["Salary"].fillna(mean_salary)` instead of using `inplace=True` on a column slice. |
| **Data Leakage (Preprocessing Leakage)** | Allowing information from the test set (`X_test`) to influence training preprocessing (such as fitting `StandardScaler` on the full dataset before splitting). Prevented in Projects 09 and 10 by calling `fit_transform(X_train)` and `transform(X_test)`. |
| **Gini Impurity** | Node impurity metric $G = 1 - \sum_{c=1}^{C} p_c^2$ used in Project 10 (`NumpyDecisionTreeClassifier._gini()`) to evaluate candidate feature splits. |
| **GST (Goods and Services Tax)** | `18%` (`Decimal("0.18")`) tax applied to restaurant order subtotals in Project 04 (`calculate_bill()`). |
| **Inertia (Within-Cluster Sum of Squares)** | Unsupervised clustering objective $\sum_{i=1}^{n} \|x_i - \mu_{c(i)}\|^2$ minimized by K-Means in Project 11 (`168.25` at $K=5$). |
| **JSONL (JSON Lines)** | Append-only log format where each line is a valid standalone JSON object, used in Project 02 (`outputs/operations.jsonl`). |
| **k-means++** | Centroid initialization algorithm (`NumpyKMeans._init_plusplus` in Project 11) that selects initial cluster centers with probability proportional to squared distance from existing centers. |
| **Macro F1 Score** | Unweighted arithmetic mean of per-class $F_1$ scores across all $C$ classes ($0.9932$ across 22 crop classes in Project 10). |
| **OLS (Ordinary Least Squares)** | Closed-form linear regression solution minimizing squared residuals, implemented via `np.linalg.lstsq` in `projects/09/src/fallback_ols.py`. |
| **PBKDF2-HMAC-SHA256** | Password-Based Key Derivation Function 2 using HMAC-SHA256 (`260,000` iterations + 16-byte random salt) implemented in `projects/01/src/bank.py`. |
| **Ridge Regression (L2 Regularization)** | Linear regression with an $L_2$ penalty $\alpha \|\beta\|_2^2$ (`alpha=10.0` in Project 09) solved via $(X^T X + \alpha I)\beta = X^T (y - \bar{y})$. |
| **Silhouette Score** | Clustering quality metric $s \in [-1, 1]$ comparing intra-cluster distance $a(i)$ to nearest-neighbor cluster distance $b(i)$ (`0.4166` at $K=5$ in Project 11). |
| **UPI VPA (Unified Payments Interface Virtual Payment Address)** | Identifier formatted as `merchant@bank` encoded into `upi://pay?pa=...` URIs in Project 04 (`build_upi_uri()` defaults to safe demo VPA `demo-restaurant@upi`). |
| **Zip Slip** | Archive extraction vulnerability where member filenames contain `../` paths to overwrite files outside the target directory; prevented in Project 02 (`restore_backup()`) via `_safe_path()`. |

## 24. References and Source-Code Navigation

### 24.1 Root Governance & Configuration
-  — Repository overview, visual gallery, and quickstart commands
-  — Monorepo design philosophy and hybrid interface architecture
-  — `v2.0.0` and `v1` engineering transformation log
-  — Contribution rules and archive preservation guidelines
-  — Local execution vs. Streamlit Cloud deployment boundaries
-  — Developer environment setup and verification commands
-  — Portfolio showcase summaries
-  — Complete audit of the original 22-file `Python.zip` archive
-  — Source traceability map from `learning-archive/` to `projects/`
-  — Part 2.1 test (`35/35`) and security scan (`0/146`) report
-  — Security controls and local-only demonstration disclaimers
-  — Ruff linter and Pytest configuration
-  — Consolidated Python package dependencies
-  — Git ignore rules for caches, virtual environments, `.env`, `*.db`, and `qr.jpeg`
-  — GitHub Actions CI workflow

### 24.2 Quality Scripts & Engineering Reports
-  — Automated test runner across all 11 projects
-  — General-pattern security and privacy scanner
- [INITIAL\_REPOSITORY\_ASSESSMENT.md](docs/INITIAL_REPOSITORY_ASSESSMENT.md) — Pre-v2 baseline assessment and upgrade roadmap
- [GITHUB\_READINESS\_REPORT.md](docs/GITHUB_READINESS_REPORT.md) — Audit of Part 2 and Part 2.1 fixes and verification results
- [FILE\_CHANGE\_REPORT.md](docs/FILE_CHANGE_REPORT.md) — Complete file addition, modification, and removal inventory

### 24.3 All 11 Standalone Projects (`projects/`)
1. **Project 01:**  ·  ·  ·  ·
2. **Project 02:**  ·  ·  ·  ·
3. **Project 03:**  ·  ·  ·  ·
4. **Project 04:**  ·  ·  ·  ·
5. **Project 05:**  ·  ·  ·  ·  ·
6. **Project 06:**  ·  ·  ·  ·  ·
7. **Project 07:**  ·  ·  ·  ·
8. **Project 08:**  ·  ·  ·  ·
9. **Project 09:**  ·  ·  ·  ·  ·
10. **Project 10:**  ·  ·  ·  ·  ·
11. **Project 11:**  ·  ·  ·  ·  ·

### 24.4 Learning Archive & Unassigned Datasets
- **Cleaned Reference Notebooks:**  ·  ·
- **Original Notebooks:**  ·  ·  ·  ·  ·  ·  ·  ·
- **Original Scripts & Exercises:**  ·  ·  ·  ·  ·
- **Unassigned Datasets:**  ·  ·
