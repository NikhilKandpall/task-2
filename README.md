# Data Visualization and Storytelling — Task 2

## Overview
This project demonstrates retail sales analysis with a reproducible dataset, Python charts, and a visual report.

## Dataset
`superstore_sales_synthetic.csv` contains 1,800 generated records from 2023–2024. **It is synthetic demonstration data, not the official Sample Superstore dataset or real customer transactions.**

## Visualizations
1. Sales by product category
2. Monthly sales trend
3. Sales by region
4. Profit by sub-category
5. KPI dashboard (sales, profit, orders, average discount)

## Files
- `superstore_sales_synthetic.csv` — dataset
- `analysis.py` — chart-generation script
- `charts/` — individual chart images
- `dashboard_overview.png` — dashboard screenshot/image
- `visual_report.pdf` — written visual report
- `requirements.txt` — Python dependencies
- `index.html` — simple dashboard preview

## Run
```bash
python -m pip install -r requirements.txt
python analysis.py
```

## Power BI recreation
Import the CSV using **Get Data → Text/CSV**. Add a bar chart (Category vs Sum of Sales), line chart (Order_Date vs Sum of Sales), bar chart (Region vs Sum of Sales), bar chart (Sub_Category vs Sum of Profit), and KPI cards for sales, profit, distinct orders, and average discount.

## Tools
Python, pandas, NumPy, Matplotlib, and ReportLab.
