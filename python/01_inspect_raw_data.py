"""
Phase 1: Raw Dataset Verification & Excel Inspection Script
---------------------------------------------------------
Checks that the Olist E-Commerce CSV files are present in `dataset/`,
profiles their structure (rows, columns, missing values, duplicates),
and exports an Excel validation workbook (`documentation/raw_data_inspection.xlsx`)
so you can inspect the raw data easily in Microsoft Excel.

Usage:
    python python/01_inspect_raw_data.py
"""

from pathlib import Path
import sys

# Resolve project root relative to this script so it works from any directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_ROOT / "dataset"
DOCS_DIR = PROJECT_ROOT / "documentation"
OUTPUT_EXCEL = DOCS_DIR / "raw_data_inspection.xlsx"

# Core tables required for the project
REQUIRED_FILES = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "product_categories": "product_category_name_translation.csv",
}

OPTIONAL_FILES = {
    "order_reviews": "olist_order_reviews_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
}


def check_files() -> tuple[list[tuple[str, Path]], list[str]]:
    """Verify which required and optional CSV files exist in dataset/."""
    found: list[tuple[str, Path]] = []
    missing_required: list[str] = []

    print("=" * 65)
    print("CHECK 1: Verifying Olist CSV files in dataset/")
    print("=" * 65)

    for table_name, filename in REQUIRED_FILES.items():
        path = DATASET_DIR / filename
        if path.exists():
            size_mb = path.stat().st_size / (1024 * 1024)
            print(f"  [OK]      {filename:<42} ({size_mb:6.2f} MB)")
            found.append((table_name, path))
        else:
            print(f"  [MISSING] {filename:<42} (REQUIRED)")
            missing_required.append(filename)

    for table_name, filename in OPTIONAL_FILES.items():
        path = DATASET_DIR / filename
        if path.exists():
            size_mb = path.stat().st_size / (1024 * 1024)
            print(f"  [OK]      {filename:<42} ({size_mb:6.2f} MB) [optional]")
            found.append((table_name, path))
        else:
            print(f"  [SKIP]    {filename:<42} (optional)")

    return found, missing_required


def build_excel_report(found: list[tuple[str, Path]]) -> None:
    """Profile each CSV using Pandas and export an Excel validation report."""
    try:
        import pandas as pd
    except ImportError:
        print("\n[INFO] pandas is not installed yet. Run:")
        print("       pip install -r requirements.txt")
        sys.exit(1)

    print("\n" + "=" * 65)
    print("CHECK 2: Profiling raw CSV files and building Excel report")
    print("=" * 65)

    summary_rows = []
    column_rows = []

    for table_name, path in found:
        # Read CSV as raw data without modifying anything on disk
        df = pd.read_csv(path, low_memory=False)
        dup_rows = int(df.duplicated().sum())
        total_missing = int(df.isna().sum().sum())

        summary_rows.append(
            {
                "table_name": table_name,
                "csv_file": path.name,
                "row_count": len(df),
                "column_count": len(df.columns),
                "duplicate_rows": dup_rows,
                "total_missing_cells": total_missing,
            }
        )

        for col in df.columns:
            missing_count = int(df[col].isna().sum())
            missing_pct = round((missing_count / len(df) * 100), 2) if len(df) > 0 else 0.0
            column_rows.append(
                {
                    "table_name": table_name,
                    "column_name": col,
                    "inferred_dtype": str(df[col].dtype),
                    "non_null_count": int(df[col].notna().sum()),
                    "missing_count": missing_count,
                    "missing_pct": missing_pct,
                    "unique_values": int(df[col].nunique(dropna=True)),
                    "sample_value": str(df[col].dropna().iloc[0]) if df[col].notna().any() else "",
                }
            )

        print(
            f"  {table_name:<20} rows={len(df):>9,} | cols={len(df.columns):>2} | "
            f"dups={dup_rows:>7,} | missing_cells={total_missing:>8,}"
        )

    summary_df = pd.DataFrame(summary_rows)
    columns_df = pd.DataFrame(column_rows)

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(OUTPUT_EXCEL, engine="openpyxl") as writer:
        summary_df.to_excel(writer, sheet_name="Table_Summary", index=False)
        columns_df.to_excel(writer, sheet_name="Column_Profile", index=False)

    print(f"\n[DONE] Excel inspection report saved to:\n       {OUTPUT_EXCEL}")


def main() -> None:
    if not DATASET_DIR.exists():
        print(f"[ERROR] Dataset directory does not exist: {DATASET_DIR}")
        sys.exit(1)

    found, missing_required = check_files()

    if missing_required:
        print("\n" + "=" * 65)
        print("ACTION REQUIRED: Download the Olist dataset before continuing.")
        print("=" * 65)
        print("Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce")
        print(f"Extract all CSV files into: {DATASET_DIR}")
        print(f"Missing required files ({len(missing_required)}):")
        for name in missing_required:
            print(f"  - {name}")
        sys.exit(2)

    build_excel_report(found)


if __name__ == "__main__":
    main()
