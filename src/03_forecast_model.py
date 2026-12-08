import pandas as pd, numpy as np, json, joblib
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'outputs/cleaned_retail_sales.csv',parse_dates=['date'])
daily=df.groupby('date',as_index=False).agg(sales=('sales','sum'),promotion=('promotion','mean'),holiday=('holiday','max'))
daily=daily.sort_values('date')
daily['dayofweek']=daily.date.dt.dayofweek
daily['month']=daily.date.dt.month
daily['dayofyear']=daily.date.dt.dayofyear
daily['weekofyear']=daily.date.dt.isocalendar().week.astype(int)
for lag in [1,7,14,28]:
    daily[f'lag_{lag}']=daily.sales.shift(lag)
daily['rolling_mean_7']=daily.sales.shift(1).rolling(7).mean()
daily['rolling_mean_28']=daily.sales.shift(1).rolling(28).mean()
daily=daily.dropna().reset_index(drop=True)
features=['promotion','holiday','dayofweek','month','dayofyear','weekofyear','lag_1','lag_7','lag_14','lag_28','rolling_mean_7','rolling_mean_28']
cut=int(len(daily)*0.8)
train,test=daily.iloc[:cut],daily.iloc[cut:]
model=RandomForestRegressor(n_estimators=250,max_depth=12,min_samples_leaf=2,random_state=42,n_jobs=-1)
model.fit(train[features],train.sales)
pred=model.predict(test[features])
metrics={'MAE':float(mean_absolute_error(test.sales,pred)),'RMSE':float(np.sqrt(mean_squared_error(test.sales,pred))),'R2':float(r2_score(test.sales,pred)),'train_rows':int(len(train)),'test_rows':int(len(test)),'test_period_start':str(test.date.min().date()),'test_period_end':str(test.date.max().date())}
(ROOT/'outputs').mkdir(exist_ok=True)
with open(ROOT/'outputs/model_metrics.json','w') as f: json.dump(metrics,f,indent=2)
out=test[['date','sales']].copy(); out['forecast']=pred; out.to_csv(ROOT/'outputs/test_forecasts.csv',index=False)
joblib.dump({'model':model,'features':features},ROOT/'outputs/retail_sales_model.joblib')
print(json.dumps(metrics,indent=2))
