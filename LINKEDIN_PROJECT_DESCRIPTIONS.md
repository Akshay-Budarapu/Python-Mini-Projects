# LinkedIn Project Showcase Descriptions

Ready-to-post descriptions written in a natural, technically accurate voice suitable for a developing Python programmer. Replace `<YOUR_GITHUB_REPO_URL>` with your published GitHub URL before posting.

---

## 1. OOP Banking System
**Intro:** I refactored one of my early Python Object-Oriented Programming scripts into a clean, tested CLI banking application.  
**Problem Addressed:** Practicing how encapsulation and authentication state protect sensitive account operations from unauthorized access or invalid inputs.  
**Features Implemented:**
- Original work: Private account balance (`__balance`), login/logout flow, deposit, withdrawal, balance check, and a single-action-per-login rule.
- Enhancements: Added salted SHA-256 password hashing, 3-attempt account lockout, transaction history logging, input validation, and 6 unit tests.  
**Technologies Used:** Python (OOP, `hashlib`, `hmac`, `dataclasses`, `unittest`).  
**What I Learned:** How to pair OOP encapsulation with basic security practices like salted hashing and defensive input validation.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/01-oop-banking-system`  
**Suggested Visual:** Screenshot of the terminal demo showing deposit, withdrawal, auto-logout, and the transaction history table.

---

## 2. CLI Text File Manager
**Intro:** I turned my Python file-handling practice module into a standalone command-line text file manager.  
**Problem Addressed:** Performing common text-file tasks (viewing, appending, searching, deleting lines, and checking stats) safely without crashing on missing files or invalid line numbers.  
**Features Implemented:**
- Original work: `FileManager` class supporting read, append, overwrite, and safe line deletion.
- Enhancements: Added `pathlib` cross-platform paths, keyword search with line numbers, line/word/byte stats, error handling, CLI menu, and 5 unit tests.  
**Technologies Used:** Python (`pathlib`, `argparse`, `unittest`).  
**What I Learned:** Writing safer file I/O with context managers and separating reusable file logic from CLI prompts.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/02-cli-file-manager`  
**Suggested Visual:** Terminal screenshot showing numbered file lines, keyword search output, and line deletion.

---

## 3. Ride-Sharing OOP System
**Intro:** I extracted my Python inheritance exercise into a small OOP ride-booking simulator.  
**Problem Addressed:** Modeling how riders, drivers, vehicle availability, and distance-based fares interact cleanly using classes.  
**Features Implemented:**
- Original work: `User` base class with private phone attribute, `Rider` and `Driver` subclasses, ride acceptance, and Rs. 20/km fare calculation.
- Enhancements: Added a `RideManager` dispatcher, ride completion that frees driver availability and updates location, phone masking, CLI menu, and unit tests.  
**Technologies Used:** Python (OOP inheritance, encapsulation, `dataclasses`, `unittest`).  
**What I Learned:** Designing clean class hierarchies and coordinating state transitions across multiple objects.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/03-ride-sharing-oop-system`  
**Suggested Visual:** Terminal screenshot of booking a ride, checking driver availability, and completing the trip.

---

## 4. Restaurant Billing & UPI QR Payment System
**Intro:** I extracted and cleaned up a restaurant billing project from my Python fundamentals notebook that calculates itemized bills, GST, discounts, and UPI payment links.  
**Problem Addressed:** Automating multi-item order totals, 18% GST, optional coupon discounts, and receipt formatting in the terminal.  
**Features Implemented:**
- Original work: 20-item menu, multi-item cart, 18% GST, 10% coupon discount, and Card/UPI/QR payment options.
- Enhancements: Modularized cart & billing classes, added environment-variable UPI configuration (no hardcoded personal details), receipt file export, graceful fallback when `qrcode` is not installed, and unit tests.  
**Technologies Used:** Python, `qrcode` (optional), `Pillow`, `unittest`.  
**What I Learned:** Structuring pricing logic cleanly, validating user input, and keeping personal payment info out of public code.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/04-restaurant-billing-and-qr-payment`  
**Suggested Visual:** Screenshot of the formatted receipt output (`outputs/demo_receipt.txt`) alongside a demo QR code.

---

## 5. Even-Odd & Number Betting Game (CLI + Tkinter GUI)
**Intro:** I organized my Python betting game experiments—originally spread across 4 notebook cells—into a structured CLI and Tkinter desktop application (using virtual coins).  
**Problem Addressed:** Separating game rules and wager validation from UI code so both terminal and Tkinter interfaces share the same tested engine.  
**Features Implemented:**
- Original work: Number guessing (0–9, 10x payout), Even-Odd mode (2x payout), virtual balance tracking, and a dark-themed Tkinter GUI.
- Enhancements: Built a decoupled `BettingGameEngine` with input validation, seeded RNG for deterministic testing, round history, and unit tests.  
**Technologies Used:** Python, `random`, `tkinter`, `unittest`.  
**What I Learned:** Why separating business logic from GUI code makes small apps much easier to debug and test.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/05-even-odd-number-betting-game`  
**Suggested Visual:** Screenshot of the dark-mode Tkinter GUI window (`python main.py --gui`) or the CLI demo output.

---

## 6. Student Database Manager (MySQL + SQLite)
**Intro:** I refactored my MySQL + Tkinter student data-entry notebook into a safer, portable CRUD application supporting both MySQL and local SQLite.  
**Problem Addressed:** Practicing relational database connectivity in Python while following secure credential and query habits.  
**Features Implemented:**
- Original work: Table setup, single and batch (`executemany`) inserts, `SELECT`, `UPDATE`, CLI input, and a Tkinter Student Data Entry form.
- Enhancements: Removed hardcoded database passwords (now uses `.env.example` environment variables), added parameterized SQL queries, city search, delete support, context-manager cleanup, and a zero-setup SQLite mode for local testing.  
**Technologies Used:** Python, `sqlite3`, `mysql-connector-python`, `tkinter`, `unittest`.  
**What I Learned:** Parameterized SQL queries, environment-based configuration, and abstracting database backends cleanly.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/06-student-database-manager`  
**Suggested Visual:** Screenshot of the CLI CRUD demo output or the Tkinter Student Data Entry form.

---

## 7. NBA Player Data Analysis
**Intro:** I turned my Pandas data-cleaning notebook on NBA player rosters into a reproducible Python analysis and visualization script.  
**Problem Addressed:** Auditing and cleaning missing values (104 missing cells across 458 rows) before summarizing team payrolls, positions, and college pipelines.  
**Features Implemented:**
- Original work: Missing-value audit, mean salary imputation, duplicate checks, College/Age filtering, and `groupby` analysis.
- Enhancements: Fixed Pandas chained-assignment warnings, automated JSON summary reporting, generated 3 Seaborn/Matplotlib charts, and added unit tests.  
**Technologies Used:** Python, `pandas`, `matplotlib`, `seaborn`.  
**What I Learned:** Handling real-world missing values cleanly and turning notebook exploration into a repeatable script.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/07-nba-player-data-analysis`  
**Suggested Visual:** `outputs/top10_team_payroll.png` or `outputs/salary_by_position.png`.

---

## 8. Airline Flight Delay Analysis
**Intro:** I expanded my Pandas exploration of US airport flight statistics (2003–2016) into a standalone delay-analysis pipeline.  
**Problem Addressed:** Understanding which airports experience the most delays, what causes them most frequently, and how annual delay rates shifted over time across 52.4M flights.  
**Features Implemented:**
- Original work: Loading `airlines.csv`, schema inspection, column renaming, and airport frequency counts.
- Enhancements: Replaced hardcoded Windows paths with portable relative paths, computed delay-cause totals and annual delay rates, generated 3 charts, and added unit tests.  
**Technologies Used:** Python, `pandas`, `matplotlib`, `seaborn`.  
**What I Learned:** Aggregating multi-year tabular datasets and structuring reproducible visual EDA outputs.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/08-airline-flight-delay-analysis`  
**Suggested Visual:** `outputs/delay_causes_breakdown.png` or `outputs/yearly_delay_rate_trend.png`.

---

## 9. Solar Power Generation Prediction (Linear Regression)
**Intro:** I extracted my solar power regression experiment from a multi-topic ML notebook into a standalone Python project.  
**Problem Addressed:** Estimating photovoltaic power output (`generated_power_kw`) from 20 weather and solar-angle features using Linear Regression.  
**Features Implemented:**
- Original work: 80/20 train/test split, `StandardScaler`, and `LinearRegression` on 4,213 solar generation records.
- Enhancements: Fixed notebook errors, ensured leakage-free scaling, computed full train/test metrics (Test MAE: 391.79 kW, Test R²: 0.718), ranked standardized feature coefficients, and generated diagnostic plots.  
**Technologies Used:** Python, `scikit-learn`, `pandas`, `numpy`, `matplotlib`, `seaborn`.  
**What I Learned:** Preventing data leakage during preprocessing and interpreting standardized regression coefficients alongside residual/actual-vs-predicted plots.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/09-solar-power-generation-prediction`  
**Suggested Visual:** `outputs/actual_vs_predicted.png` or `outputs/top_feature_coefficients.png`.

---

## 10. Crop Recommendation System (Decision Tree Classifier)
**Intro:** I turned my agricultural crop-classification experiment into a modular Python CLI project that recommends one of 22 crops from soil and weather inputs.  
**Problem Addressed:** Matching soil nutrients (N, P, K), temperature, humidity, pH, and rainfall to suitable crops using supervised classification.  
**Features Implemented:**
- Original work: EDA, feature scaling, `DecisionTreeClassifier`, and a `crop_recommend()` prediction function on 2,200 labeled records.
- Enhancements: Fixed filename casing and scaler warnings, added stratified train/test splitting, Macro Precision/Recall/F1 metrics (99.3% test accuracy), a 22×22 confusion matrix chart, CLI arguments, and input validation.  
**Technologies Used:** Python, `scikit-learn`, `pandas`, `numpy`, `matplotlib`, `seaborn`.  
**What I Learned:** Evaluating multi-class classifiers beyond accuracy using macro F1 and confusion matrices, and exposing ML models cleanly via CLI.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/10-crop-recommendation-system`  
**Suggested Visual:** `outputs/confusion_matrix.png` or `outputs/feature_importances.png`.

---

## 11. Mall Customer Segmentation (K-Means Clustering)
**Intro:** I extracted my K-Means customer clustering experiment into a complete unsupervised learning mini-project with cluster profiling and visualizations.  
**Problem Addressed:** Grouping 200 mall customers by Age, Annual Income, and Spending Score to identify distinct shopper segments.  
**Features Implemented:**
- Original work: Feature scaling, Elbow inertia analysis (`K=2..11`), and 5-cluster K-Means segmentation.
- Enhancements: Added deterministic seeding (`random_state=42`), Silhouette Score evaluation (`0.4166` at K=5), automated cluster profile tables, CSV export, and 3 visual plots.  
**Technologies Used:** Python, `scikit-learn`, `pandas`, `numpy`, `matplotlib`, `seaborn`.  
**What I Learned:** Pairing the Elbow method with Silhouette Scores and translating numeric cluster IDs into clear customer segment summaries.  
**GitHub Link:** `<YOUR_GITHUB_REPO_URL>/tree/main/projects/11-mall-customer-segmentation`  
**Suggested Visual:** `outputs/clusters_income_vs_spending.png` or `outputs/elbow_and_silhouette.png`.
