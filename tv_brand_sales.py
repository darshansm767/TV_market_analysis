import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from fpdf import FPDF
import os

# ---------------------------------------------------------
# 1. Dataset Loading & Exploration
# ---------------------------------------------------------
file_path =  r"D:\SMD\python_project_3\Televisions.csv"
df = pd.read_csv(file_path)

print("Dataset Loaded Successfully!")
print("--- Shape of Dataset ---")
print(df.shape)
print("\n--- Missing Values ---")
print(df.isnull().sum())

# ---------------------------------------------------------
# 2. Data Preprocessing & Cleaning
# ---------------------------------------------------------
def clean_price(val):
    if pd.isna(val):
        return np.nan
    # Remove currency symbol, commas, and whitespace
    cleaned = str(val).replace('₹', '').replace(',', '').strip()
    return float(cleaned) if cleaned else np.nan

# Clean price columns
df['discount_price'] = df['discount_price'].apply(clean_price)
df['actual_price'] = df['actual_price'].apply(clean_price)

# Clean ratings and number of ratings
df['ratings'] = pd.to_numeric(df['ratings'], errors='coerce')
df['no_of_ratings'] = df['no_of_ratings'].astype(str).str.replace(',', '').str.strip()
df['no_of_ratings'] = pd.to_numeric(df['no_of_ratings'], errors='coerce').fillna(0).astype(int)

# Engineer features
df['discount_percent'] = ((df['actual_price'] - df['discount_price']) / df['actual_price'] * 100).round(2)
df['brand'] = df['name'].str.split().str[0]

# Drop rows where essential price data is missing and save
df.dropna(subset=['actual_price'], inplace=True)
df.to_csv("cleaned_televisions.csv", index=False)
print("Data cleaned and saved to 'cleaned_televisions.csv'")

# ---------------------------------------------------------
# 3. KPI Visualization Generation
# ---------------------------------------------------------
sns.set_theme(style="whitegrid")

# Chart 1: Distribution of Actual Prices
plt.figure(figsize=(8, 4))
sns.histplot(df['actual_price'], bins=30, kde=True, color='royalblue')
plt.title('1. Distribution of Actual Television Prices')
plt.xlabel('Actual Price (₹)')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('chart1_price_dist.png')
plt.close()

# Chart 2: Ratings vs. Number of Ratings
plt.figure(figsize=(8, 4))
sns.scatterplot(data=df, x='ratings', y='no_of_ratings', alpha=0.6, color='darkorange')
plt.title('2. Customer Ratings vs. Review Volume (Popularity)')
plt.xlabel('Rating (Out of 5)')
plt.ylabel('Number of Ratings')
plt.tight_layout()
plt.savefig('chart2_ratings_vs_volume.png')
plt.close()

# Chart 3: Top 10 Most Frequent Brands
plt.figure(figsize=(8, 4))
top_brands = df['brand'].value_counts().head(10)
sns.barplot(x=top_brands.values, y=top_brands.index, palette='viridis')
plt.title('3. Top 10 Most Frequent Brands')
plt.xlabel('Number of Models Listed')
plt.ylabel('Brand')
plt.tight_layout()
plt.savefig('chart3_top_brands.png')
plt.close()

# Chart 4: Discount Percentage Distribution for Top 5 Brands
plt.figure(figsize=(8, 4))
top_brand_names = df['brand'].value_counts().head(5).index
df_top_brands = df[df['brand'].isin(top_brand_names)]
sns.boxplot(data=df_top_brands, x='brand', y='discount_percent', palette='Set2')
plt.title('4. Discount Percentage Distribution for Top 5 Brands')
plt.xlabel('Brand')
plt.ylabel('Discount (%)')
plt.tight_layout()
plt.savefig('chart4_discounts.png')
plt.close()

# Chart 5: Correlation: Actual Price vs. Discount Price
plt.figure(figsize=(8, 4))
sns.regplot(data=df, x='actual_price', y='discount_price', scatter_kws={'alpha':0.4}, line_kws={'color':'red'})
plt.title('5. Correlation: Actual Price vs. Discount Price')
plt.xlabel('Actual Price (₹)')
plt.ylabel('Discount Price (₹)')
plt.tight_layout()
plt.savefig('chart5_price_correlation.png')
plt.close()

# Chart 6: Market Share of Top 4 Brands vs. Others
plt.figure(figsize=(6, 6))
brand_counts = df['brand'].value_counts()
top_4 = brand_counts.head(4)
others = pd.Series([brand_counts.iloc[4:].sum()], index=['Others'])
pie_data = pd.concat([top_4, others])
plt.pie(pie_data, labels=pie_data.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
plt.title('6. Market Share of Listed Models')
plt.tight_layout()
plt.savefig('chart6_market_share.png')
plt.close()

print("All 6 KPI charts generated and saved successfully!")

# ---------------------------------------------------------
# 4. PDF Report Generation
# ---------------------------------------------------------
class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 16)
        self.cell(0, 10, "Television E-Commerce KPI Market Report", ln=True, align="C")
        self.ln(10)
        
    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}", align="C")

pdf = PDFReport()
pdf.set_auto_page_break(auto=True, margin=15)

# Chart layout mapping
charts = [
    'chart1_price_dist.png',
    'chart2_ratings_vs_volume.png',
    'chart3_top_brands.png',
    'chart4_discounts.png',
    'chart5_price_correlation.png',
    'chart6_market_share.png'
]

# Add charts to PDF (2 per page)
for i, chart in enumerate(charts):
    if i % 2 == 0:
        pdf.add_page()
    # Position logic: Left align, alternating Y axis for top and bottom of page
    pdf.image(chart, x=15, y=30 if (i % 2 == 0) else 140, w=180)

pdf.output("TV_Market_Analysis_Report.pdf")
print("PDF Report 'TV_Market_Analysis_Report.pdf' generated successfully!")