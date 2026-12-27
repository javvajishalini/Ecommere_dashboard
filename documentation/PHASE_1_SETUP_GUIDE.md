# Phase 1 Setup Guide

This guide walks you through everything needed to finish **Phase 1: Dataset Acquisition and Project Setup**.

## 1. Environment Check Results
- **Python:** 3.13.15 (installed)
- **pip:** 26.2.1 (installed)
- **Git:** 2.54.0 (installed)
- **PostgreSQL:** 18.6 installed at `C:\Program Files\PostgreSQL\18\bin\psql.exe` (PostgreSQL 16 folder also detected)
- **Python Analytics Libraries:** Need to be installed from `requirements.txt` (`pandas`, `numpy`, `openpyxl`, `psycopg2-binary`, `SQLAlchemy`, `python-dotenv`, `kaggle`)
- **Power BI Desktop:** Not detected at the default `C:\Program Files\Microsoft Power BI Desktop` path (it may be installed via the Microsoft Store, or you can install it free from Microsoft Store / https://powerbi.microsoft.com/desktop/)

## 2. Create a Python Virtual Environment & Install Packages
Open PowerShell inside `Ecommerce-Sales-Analytics/`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> Why use `.venv`? It keeps this project's packages neatly isolated from the rest of your computer.

## 3. Download the Olist Dataset
1. Visit: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
2. Sign in (or create a free Kaggle account) and click **Download**.
3. Unzip the downloaded archive and copy the CSV files directly into:
   ```
   Ecommerce-Sales-Analytics/dataset/
   ```
   Make sure the 7 required CSV files listed in `dataset/README.md` are placed directly inside `dataset/` (not inside a nested subfolder).

## 4. Run the Raw Data Verification & Excel Inspection Script
Once the CSV files are in `dataset/` and packages are installed:

```powershell
python python/01_inspect_raw_data.py
```

This script will:
- Confirm all required CSV files exist and show file sizes.
- Count rows, columns, duplicate rows, and missing cells **without modifying any raw CSV**.
- Generate `documentation/raw_data_inspection.xlsx` with two tabs (`Table_Summary` and `Column_Profile`) for easy inspection in Microsoft Excel.

## 5. Initial Excel Validation Checklist
Open `documentation/raw_data_inspection.xlsx` (and optionally peek at `olist_orders_dataset.csv` and `olist_products_dataset.csv` in Excel) and notice:
- Which columns have missing values?
- Which date columns look like text timestamps?
- Are Portuguese category names mapped cleanly via `product_category_name_translation.csv`?
- Do `olist_order_items_dataset.csv` and `olist_order_payments_dataset.csv` have multiple rows per `order_id`? (Understanding this prevents **double counting** later in SQL and Power BI!)
