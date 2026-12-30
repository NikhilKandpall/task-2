"""Rebuild the charts from the included synthetic retail sales CSV."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "superstore_sales_synthetic.csv"
OUT = ROOT / "charts"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA, parse_dates=["Order_Date"])

print("Rows:", len(df))
print("Total sales:", round(df["Sales"].sum(), 2))
print("Total profit:", round(df["Profit"].sum(), 2))
print("Orders:", df["Order_ID"].nunique())
print("Average discount:", round(df["Discount"].mean(), 4))

category = df.groupby("Category")["Sales"].sum().sort_values()
plt.figure(figsize=(9,5)); category.plot(kind="barh", title="Sales by product category")
plt.xlabel("Sales (USD)"); plt.tight_layout()
plt.savefig(OUT/"sales_by_category.png", dpi=160); plt.close()

monthly = (df.assign(Month=df["Order_Date"].dt.to_period("M").dt.to_timestamp())
             .groupby("Month")["Sales"].sum())
plt.figure(figsize=(10,5)); monthly.plot(marker="o", title="Monthly sales trend")
plt.ylabel("Sales (USD)"); plt.grid(alpha=.25); plt.tight_layout()
plt.savefig(OUT/"monthly_sales_trend.png", dpi=160); plt.close()

region = df.groupby("Region")["Sales"].sum().sort_values()
plt.figure(figsize=(8,5)); region.plot(kind="barh", title="Sales by region")
plt.xlabel("Sales (USD)"); plt.tight_layout()
plt.savefig(OUT/"sales_by_region.png", dpi=160); plt.close()

profit = df.groupby("Sub_Category")["Profit"].sum().sort_values()
plt.figure(figsize=(9,6)); profit.plot(kind="barh", title="Profit by sub-category")
plt.xlabel("Profit (USD)"); plt.tight_layout()
plt.savefig(OUT/"profit_by_subcategory.png", dpi=160); plt.close()
