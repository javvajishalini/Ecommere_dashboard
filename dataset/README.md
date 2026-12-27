# Original Dataset Folder (`dataset/`)

> **Important Rule:** Keep original raw CSV files untouched in this folder. Never edit or overwrite them directly. All cleaned outputs will be saved to `../cleaned_data/`.

## Dataset Source
- **Name:** Brazilian E-Commerce Public Dataset by Olist
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Required CSV Files (Place Directly Inside `dataset/`)

| CSV Filename | Table Purpose | Required? |
|---|---|---|
| `olist_customers_dataset.csv` | Customer IDs, unique customer IDs, ZIP, city, state | Yes |
| `olist_orders_dataset.csv` | Order ID, customer ID, order status, lifecycle timestamps | Yes |
| `olist_order_items_dataset.csv` | Line items per order, product ID, seller ID, item price, freight | Yes |
| `olist_products_dataset.csv` | Product ID, category name (Portuguese), physical dimensions | Yes |
| `olist_order_payments_dataset.csv` | Payment sequence, type, installments, payment value | Yes |
| `olist_sellers_dataset.csv` | Seller ID, ZIP, city, state | Yes |
| `product_category_name_translation.csv` | Portuguese-to-English product category mapping | Yes |
| `olist_order_reviews_dataset.csv` | Optional: customer review scores and timestamps | Optional |
| `olist_geolocation_dataset.csv` | Optional: ZIP code latitude/longitude coordinates | Optional |

## How to Download

### Option A: Manual Download (Easiest for Beginners)
1. Open https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce (sign in or create a free Kaggle account).
2. Click **Download** to download `archive.zip`.
3. Extract all CSV files directly into this folder:
   `Ecommerce-Sales-Analytics/dataset/`

### Option B: Kaggle CLI Download
1. In Kaggle, go to **Settings → API → Create New Token** (downloads `kaggle.json`).
2. Place `kaggle.json` in `C:\Users\<YourUsername>\.kaggle\kaggle.json`.
3. Run from the project root:
   ```powershell
   kaggle datasets download -d olistbr/brazilian-ecommerce -p dataset --unzip
   ```
