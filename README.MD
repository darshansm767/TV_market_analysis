# 📺 Television E-Commerce Market Analysis

A Python data analytics project that cleans and analyzes an Amazon India televisions dataset to surface pricing, discounting, brand, and customer-rating trends — and compiles the findings into a 6-chart KPI report (PNG + PDF).

## 📂 Project Structure

```
.
├── Televisions.csv                  # Raw scraped dataset (input)
├── cleaned_televisions.csv          # Cleaned dataset (generated output)
├── tv_brand_sales.py                # Main ETL + visualization + reporting script
├── chart1_price_dist.png            # Distribution of actual prices
├── chart2_ratings_vs_volume.png     # Ratings vs. number of ratings
├── chart3_top_brands.png            # Top 10 brands by listing count
├── chart4_discounts.png             # Discount % by top 5 brands
├── chart5_price_correlation.png     # Actual price vs. discount price
├── chart6_market_share.png          # Market share (top 4 brands vs. others)
└── TV_Market_Analysis_Report.pdf    # Auto-generated 3-page PDF report
```

## 🔍 About the Dataset

The raw data (`Televisions.csv`) contains **1,104 television listings** scraped from Amazon.in, with the following fields:

| Column | Description |
|---|---|
| `name` | Full product title |
| `main_category` / `sub_category` | Product category labels |
| `image` / `link` | Product image and Amazon listing URL |
| `ratings` | Average customer rating (out of 5) |
| `no_of_ratings` | Number of customer ratings |
| `discount_price` | Listed sale price (₹) |
| `actual_price` | MRP / list price (₹) |

After cleaning, two features are engineered:
- **`discount_percent`** — `(actual_price − discount_price) / actual_price × 100`
- **`brand`** — extracted from the first word of `name`

## ⚙️ What `tv_brand_sales.py` Does

1. **Load & explore** — reads the raw CSV, prints shape and null counts.
2. **Clean**
   - Strips `₹` symbols and commas from `discount_price` / `actual_price` and converts to numeric.
   - Coerces `ratings` to numeric and `no_of_ratings` to integer (missing → 0).
3. **Feature engineering** — adds `discount_percent` and `brand`.
4. **Filter & save** — drops rows with missing `actual_price`, leaving **733 clean records**, and writes `cleaned_televisions.csv`.
5. **Visualize** — generates 6 KPI charts with Seaborn/Matplotlib (saved as PNGs).
6. **Report** — compiles all 6 charts into `TV_Market_Analysis_Report.pdf` (2 charts per page) using FPDF.

## 📊 KPI Charts & Key Insights

| Chart | Insight |
|---|---|
| ![Price Distribution](chart1_price_dist.png) | Prices are heavily right-skewed — most TVs are priced under ₹2 lakh, with a long tail up to ₹16 lakh. Median price ≈ ₹37,000; average ≈ ₹62,200. |
| ![Ratings vs Volume](chart2_ratings_vs_volume.png) | Most listings cluster between **4.0–4.5 stars**, and the highest review volumes (up to ~48,000 ratings) also sit in that band — popular TVs tend to be well-rated. |
| ![Top Brands](chart3_top_brands.png) | **Samsung (76)**, **LG (57)**, and **Sony (37)** are the most frequently listed brands, ahead of niche/budget brands like INVANTER, Kodak, and TCL. |
| ![Discounts by Brand](chart4_discounts.png) | **Kodak** offers the highest median discount (~40%); **INVANTER** is the most inconsistent, ranging from ~2% to ~48%. Samsung, LG, and Sony hover around 30–35%. |
| ![Price Correlation](chart5_price_correlation.png) | `actual_price` and `discount_price` are very strongly correlated (near-linear), confirming discounts scale proportionally with list price. |
| ![Market Share](chart6_market_share.png) | By listing count, the market is fragmented: Samsung (10.4%), LG (7.8%), Sony (5.0%), and INVANTER (2.9%) together account for ~26%, with **151 distinct brands** splitting the remaining 73.9%. |

## 🧹 Data Quality Notes

- 212 of 733 cleaned rows have a missing `ratings` value (product has no reviews yet).
- 30 rows are missing `discount_price` (and therefore `discount_percent`), likely items with no active discount at scrape time.
- `brand` is derived heuristically from the first word of the product name and may misclassify a small number of listings (e.g., multi-word brand names).

## 🛠️ Requirements

```
pandas
numpy
matplotlib
seaborn
fpdf2
```

Install with:
```bash
pip install pandas numpy matplotlib seaborn fpdf2
```

## ▶️ Usage

> **Note:** The script currently reads from a hardcoded local path:
> `D:\SMD\python_project_3\Televisions.csv`
> Update the `file_path` variable in `tv_brand_sales.py` (or switch to a relative path like `"Televisions.csv"`) before running it elsewhere.

```bash
python tv_brand_sales.py
```

This will:
- Print dataset shape and missing-value summary to the console
- Save `cleaned_televisions.csv`
- Save 6 chart PNGs to the working directory
- Generate `TV_Market_Analysis_Report.pdf`

## 📄 License

This project is open for personal and educational use. Add a license of your choice (e.g., MIT) if distributing publicly.