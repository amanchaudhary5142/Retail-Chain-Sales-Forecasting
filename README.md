# Retail Chain Sales Forecasting

## Objective
Analyze historical retail sales and forecast the next-day chain-wide sales level using a regression model. The project includes data validation, EDA, SQL analysis, time-based feature engineering, model evaluation, charts, and a PDF report.

## Dataset note (important)
`data/retail_sales.csv` is a **synthetic demonstration dataset generated for this project** (5 stores, 4 categories, daily records from 2023-01-01 to 2025-12-31). It is not real company or retailer data. Replace it with an authorized real dataset before making business claims.

## Run
Use Python 3.10+.

```bash
python -m venv venv
# Windows PowerShell: .\venv\Scripts\Activate.ps1
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python src/01_data_validation.py
python src/02_eda.py
python src/03_forecast_model.py
python src/04_sql_analysis.py
python src/05_build_report.py
```

Run from the project root. The final report is `report/Retail_Chain_Sales_Forecasting_Report.pdf`.

## Method
- Aggregate daily store/category sales to chain-level daily sales.
- Chronological 80/20 train-test split (no random shuffling).
- Calendar, promotion, holiday, lag and rolling-average features.
- Random Forest regression; report MAE, RMSE and R-squared on the holdout period.

## Limitations
The dataset is synthetic and designed to demonstrate a complete reproducible workflow. The model's test scores are not evidence of real-world retail performance. For production use, validate on genuine historical data, account for stock-outs/pricing/weather/local events, and compare against seasonal-naive and other forecasting baselines.
