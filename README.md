# E-Commerce Sales Analytics Dashboard

An end-to-end, industry-style Data Analytics project built with **Excel**, **Python (Pandas & NumPy)**, **PostgreSQL**, and **Power BI** using Kaggle's **Brazilian E-Commerce Public Dataset by Olist**.

> **Project Status:** Phase 1 Complete (Project structure & setup files created; awaiting local Olist CSV dataset download and Python dependency installation). No statistics or findings have been generated yet.

## Tech Stack
- **Excel** — Initial dataset inspection and validation (`documentation/raw_data_inspection.xlsx`)
- **Python (Pandas & NumPy)** — Data cleaning, validation, and preprocessing
- **PostgreSQL** — Relational schema, indexing, and SQL business analysis (20+ queries)
- **Power BI** — Interactive KPI dashboard with DAX measures and filters

## Dataset Source
- **Brazilian E-Commerce Public Dataset by Olist** (Kaggle):  
  https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Project Structure
```text
Ecommerce-Sales-Analytics/
├── dataset/            # Original untouched raw CSV files (gitignored)
├── cleaned_data/       # Cleaned CSV files produced by Python (gitignored)
├── python/             # Inspection, cleaning, and DB loading scripts
├── sql/                # Schema DDL and 20+ business analysis SQL queries
├── powerbi/            # Power BI data model, DAX measures, and build guide
├── screenshots/        # Dashboard screenshots
├── documentation/      # Phase guides, Excel inspection report, learning guide
├── .env.example        # Template for local PostgreSQL credentials
├── .gitignore          # Protects secrets and excludes large CSVs
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Phase Progress
- [x] **Phase 1:** Dataset acquisition instructions and project setup
- [ ] **Phase 2:** Data cleaning using Python (Pandas & NumPy)
- [ ] **Phase 3:** PostgreSQL database creation and data import
- [ ] **Phase 4:** SQL business analysis (20+ queries)
- [ ] **Phase 5:** Power BI dashboard preparation
- [ ] **Phase 6:** Final documentation, `LEARNING_GUIDE.md`, and GitHub preparation

## Quick Start (Phase 1)
See [documentation/PHASE_1_SETUP_GUIDE.md](documentation/PHASE_1_SETUP_GUIDE.md) for step-by-step setup and dataset download instructions.
