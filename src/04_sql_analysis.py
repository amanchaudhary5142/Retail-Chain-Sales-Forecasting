import sqlite3, pandas as pd
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'outputs/cleaned_retail_sales.csv')
con=sqlite3.connect(ROOT/'outputs/retail_sales.db')
df.to_sql('sales',con,if_exists='replace',index=False)
q=(ROOT/'sql/analysis_queries.sql').read_text()
# Execute named queries individually for saved result tables
queries=[x.strip() for x in q.split(';') if x.strip() and not x.strip().startswith('--')]
for i,query in enumerate(queries,1):
    try:
        result=pd.read_sql_query(query,con)
        result.to_csv(ROOT/f'outputs/sql_result_{i}.csv',index=False)
    except Exception as e: print(f'Skipped query {i}: {e}')
con.close()
print('SQLite database and SQL result CSVs created.')
