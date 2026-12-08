import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sns.set_theme(style='whitegrid')
df=pd.read_csv(ROOT/'outputs/cleaned_retail_sales.csv',parse_dates=['date'])
daily=df.groupby('date',as_index=False).sales.sum()
plt.figure(figsize=(12,5)); plt.plot(daily.date,daily.sales,lw=1); plt.title('Total Daily Sales Across Retail Chain'); plt.xlabel('Date'); plt.ylabel('Sales'); plt.tight_layout(); plt.savefig(ROOT/'figures/daily_sales_trend.png',dpi=160); plt.close()
store_totals=df.groupby('store_id').sales.sum()
plt.figure(figsize=(9,5)); plt.bar(store_totals.index,store_totals.values); plt.title('Total Sales by Store'); plt.xlabel('Store'); plt.ylabel('Sales'); plt.tight_layout(); plt.savefig(ROOT/'figures/sales_by_store.png',dpi=160); plt.close()
cat_totals=df.groupby('category').sales.sum()
plt.figure(figsize=(9,5)); plt.bar(cat_totals.index,cat_totals.values); plt.title('Total Sales by Category'); plt.xlabel('Category'); plt.ylabel('Sales'); plt.xticks(rotation=15); plt.tight_layout(); plt.savefig(ROOT/'figures/sales_by_category.png',dpi=160); plt.close()
plt.figure(figsize=(8,5)); sns.boxplot(data=df,x='promotion',y='sales'); plt.title('Sales Distribution: Promotion vs No Promotion'); plt.tight_layout(); plt.savefig(ROOT/'figures/promotion_impact.png',dpi=160); plt.close()
summary=df.groupby(['store_id','category']).sales.agg(['sum','mean','median']).reset_index()
summary.to_csv(ROOT/'outputs/store_category_summary.csv',index=False)
print('EDA complete. Charts saved in figures/.')
