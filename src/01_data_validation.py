import pandas as pd
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data/retail_sales.csv',parse_dates=['date'])
required={'date','store_id','category','units_sold','sales','promotion','holiday'}
missing=required-set(df.columns)
if missing: raise ValueError(f'Missing columns: {missing}')
df=df.drop_duplicates()
df['sales']=df['sales'].clip(lower=0)
df['units_sold']=df['units_sold'].clip(lower=0)
df=df.dropna(subset=['date','store_id','category','sales'])
df.to_csv(ROOT/'outputs/cleaned_retail_sales.csv',index=False)
print(f'Validated dataset: {len(df):,} rows, {df.shape[1]} columns')
