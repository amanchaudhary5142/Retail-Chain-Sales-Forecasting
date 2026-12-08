
import json, pandas as pd
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'report'; OUT.mkdir(exist_ok=True)
m=json.load(open(ROOT/'outputs/model_metrics.json'))
df=pd.read_csv(ROOT/'outputs/cleaned_retail_sales.csv')
daily=df.groupby('date').sales.sum()
store=df.groupby('store_id').sales.sum().sort_values(ascending=False)
cat=df.groupby('category').sales.sum().sort_values(ascending=False)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CoverTitle',parent=styles['Title'],fontSize=23,leading=29,textColor=colors.HexColor('#17365D'),alignment=TA_CENTER,spaceAfter=12))
styles.add(ParagraphStyle(name='Sub',parent=styles['Normal'],fontSize=12,leading=18,alignment=TA_CENTER,textColor=colors.HexColor('#496581')))
styles.add(ParagraphStyle(name='H',parent=styles['Heading2'],textColor=colors.HexColor('#17365D'),spaceBefore=10,spaceAfter=6))
styles.add(ParagraphStyle(name='Small',parent=styles['BodyText'],fontSize=9,leading=13))
path=OUT/'Retail_Chain_Sales_Forecasting_Report.pdf'
doc=SimpleDocTemplate(str(path),pagesize=A4,rightMargin=48,leftMargin=48,topMargin=48,bottomMargin=48)
story=[]
story += [Spacer(1,1.0*inch),Paragraph('Retail Chain Sales Forecasting',styles['CoverTitle']),Paragraph('Exploratory Data Analysis, SQL and Regression-Based Forecasting',styles['Sub']),Spacer(1,0.5*inch)]
info=[['Student Name','Aman Chaudhary'],['Roll / Enrollment No.','18024'],['Course / Semester','B.Tech CSE / 7th Semester'],['Guide / Instructor','Anjali'],['Date of Submission','08 December 2026']]
t=Table(info,colWidths=[2.2*inch,3.5*inch],rowHeights=27)
t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),.5,colors.grey),('BACKGROUND',(0,0),(0,-1),colors.HexColor('#EAF0F6')),('FONTNAME',(0,0),(0,-1),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),8)]))
story += [t,Spacer(1,0.35*inch),Paragraph('<b>Project scope:</b> Analyze historical sales across multiple stores and product categories, identify patterns, and estimate daily chain-wide sales using a regression model.',styles['BodyText']),Spacer(1,0.15*inch),Paragraph('<b>Dataset disclosure:</b> This submission uses a generated synthetic demonstration dataset (not actual retailer records). The model metrics demonstrate the workflow only and must not be interpreted as real business performance.',styles['Small']),PageBreak()]
story += [Paragraph('1. Abstract',styles['H']),Paragraph(f"This project demonstrates an end-to-end retail sales analytics workflow using {len(df):,} daily store-category records from 5 stores and 4 categories covering 2023-01-01 to 2025-12-31. The work includes data validation, exploratory analysis, SQL summaries, time-based feature engineering, and a Random Forest regression model. A chronological holdout test produced MAE {m['MAE']:,.2f}, RMSE {m['RMSE']:,.2f}, and R-squared {m['R2']:.3f}. Because the data is synthetic, these metrics are illustrative rather than evidence of production accuracy.",styles['BodyText']),
Paragraph('2. Business Problem and Objectives',styles['H']),Paragraph('Retailers need estimates of future sales to support inventory replenishment, staffing, promotion planning, and budgeting. The objective here is to estimate total chain-wide daily sales from historical sales patterns and calendar/promotion signals. Specific objectives are to validate the data, explore store/category and temporal patterns, query the data with SQL, train a regression model, and evaluate it on a later time period.',styles['BodyText']),
Paragraph('3. Dataset and Preparation',styles['H']),Paragraph('The dataset contains date, store_id, category, units_sold, sales, promotion, and holiday. It was generated deterministically for this project and includes five stores, four categories, daily observations, a weekly pattern, annual seasonality, a gradual trend, promotion/holiday effects, and random variation. The validation script checks required columns, removes duplicate rows, handles missing required values, and clips negative sales/units to zero. The validated file is saved as outputs/cleaned_retail_sales.csv.',styles['BodyText']),
Paragraph('4. Exploratory Data Analysis',styles['H']),Paragraph(f"Total synthetic sales across the dataset were {df.sales.sum():,.2f}; average record-level sales were {df.sales.mean():,.2f}. The highest-sales store was {store.index[0]} and the highest-sales category was {cat.index[0]}. The charts below summarize the daily trend, store/category totals, and promotion comparison.",styles['BodyText']),Spacer(1,8)]
for img in ['daily_sales_trend.png','sales_by_store.png','sales_by_category.png','promotion_impact.png']:
    story.append(Image(str(ROOT/'figures'/img),width=6.0*inch,height=2.45*inch)); story.append(Spacer(1,8))
story += [PageBreak(),Paragraph('5. SQL Analysis',styles['H']),Paragraph('The project loads the cleaned dataset into a SQLite database and runs queries for total sales by store, sales by category, monthly chain sales, and average sales by promotion status. The SQL source is available in sql/analysis_queries.sql; the database and query outputs are saved in outputs/.',styles['BodyText']),
Paragraph('6. Forecasting Methodology',styles['H']),Paragraph('Daily chain-wide sales are formed by summing sales across all stores and categories. Features include day of week, month, day of year, week number, promotion/holiday indicators, lagged sales (1, 7, 14 and 28 days), and 7-/28-day rolling averages shifted by one day to avoid using the current target. Data is split chronologically: the earliest 80% is used for training and the latest 20% for testing. A RandomForestRegressor with 250 trees is trained without shuffling.',styles['BodyText']),
Paragraph('7. Model Evaluation',styles['H'])]
metric_table=[['Metric','Holdout result'],['MAE',f"{m['MAE']:,.2f}"],['RMSE',f"{m['RMSE']:,.2f}"],['R-squared',f"{m['R2']:.3f}"],['Training observations',str(m['train_rows'])],['Test observations',str(m['test_rows'])],['Test period',f"{m['test_period_start']} to {m['test_period_end']}"]]
mt=Table(metric_table,colWidths=[2.3*inch,3.4*inch])
mt.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#17365D')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.4,colors.grey),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),('PADDING',(0,0),(-1,-1),7)]))
story += [mt,Spacer(1,12),Image(str(ROOT/'figures'/'actual_vs_forecast.png'),width=6.0*inch,height=2.5*inch),
Paragraph('8. Conclusion and Recommendations',styles['H']),Paragraph('The project provides a reproducible demonstration of retail sales data preparation, descriptive analytics, SQL querying, and regression-based forecasting. For a real deployment, replace the generated dataset with authorized retailer data, add pricing/stock-out/weather/local-event variables where available, compare against seasonal-naive and other forecasting baselines, tune the model using time-series validation, and monitor forecast errors over time. Do not use the synthetic-data scores as a real-world performance claim.',styles['BodyText']),
Paragraph('9. Project Files',styles['H']),Paragraph('src/ contains the Python pipeline; data/ contains the synthetic input dataset; sql/ contains analysis queries; figures/ contains visualizations; outputs/ contains cleaned data, metrics, forecasts, a trained model and SQLite database; requirements.txt lists dependencies; README.md explains setup and execution.',styles['BodyText'])]
def footer(canvas,doc):
    canvas.saveState(); canvas.setFont('Helvetica',8); canvas.setFillColor(colors.grey)
    canvas.drawString(48,25,'Retail Chain Sales Forecasting | Academic project demonstration')
    canvas.drawRightString(A4[0]-48,25,f'Page {doc.page}'); canvas.restoreState()
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(path)
