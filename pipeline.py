from pathlib import Path
import sqlite3, json
import pandas as pd
BASE=Path(__file__).resolve().parent
RAW=BASE/'data'/'raw'; CLEAN=BASE/'data'/'clean'; OUT=BASE/'outputs'
for folder in (RAW,CLEAN,OUT): folder.mkdir(parents=True,exist_ok=True)
def load(name): return pd.read_csv(RAW/f'{name}.csv')
def write(df,name): df.to_csv(CLEAN/f'{name}.csv',index=False)
def export(df,name): df.to_csv(OUT/f'{name}.csv',index=False)
def persist(tables):
    with sqlite3.connect(OUT/'analytics.sqlite') as db:
        for name,df in tables.items(): df.to_sql(name,db,if_exists='replace',index=False)
        db.executescript((BASE/'analysis.sql').read_text())
def audit(raw,clean,rejected,duplicates):
    assert raw==clean+rejected+duplicates
    return dict(input_rows=raw,accepted=clean,rejected=rejected,duplicates_removed=duplicates)

def run():
    products=load('products'); raw=load('sales'); inventory=load('inventory'); sales=raw.copy()
    assert products.product_id.is_unique and (products.unit_price>=products.unit_cost).all()
    sales['store']=sales.store.str.strip().str.title(); sales['date']=pd.to_datetime(sales.date,errors='coerce')
    dup=sales.duplicated('sale_id'); sales=sales.loc[~dup].copy()
    valid=sales.date.notna() & sales.quantity.gt(0) & sales.discount_pct.between(0,1) & sales.product_id.isin(products.product_id) & sales.store.isin(['Dubai','Abu Dhabi','Sharjah'])
    rejected=sales.loc[~valid]; sales=sales.loc[valid].merge(products,on='product_id',validate='many_to_one')
    sales['revenue']=(sales.quantity*sales.unit_price*(1-sales.discount_pct)).round(2); sales['cost']=(sales.quantity*sales.unit_cost).round(2); sales['profit']=(sales.revenue-sales.cost).round(2); sales['month']=sales.date.dt.strftime('%Y-%m'); sales['date']=sales.date.dt.strftime('%Y-%m-%d')
    assert not inventory.duplicated(['snapshot_date','store','product_id']).any() and inventory.stock_on_hand.ge(0).all()
    inventory=inventory.merge(products,on='product_id',validate='many_to_one'); inventory['low_stock']=(inventory.stock_on_hand<=inventory.reorder_level).astype(int); inventory['stockout']=(inventory.stock_on_hand==0).astype(int); inventory['stock_value']=(inventory.stock_on_hand*inventory.unit_cost).round(2)
    for name,df in [('sales',sales),('inventory',inventory),('products',products)]: write(df,name)
    export(rejected,'rejected_sales'); report=audit(len(raw),len(sales),len(rejected),int(dup.sum())); (OUT/'quality.json').write_text(json.dumps(report,indent=2))
    persist({'sales':sales,'inventory':inventory,'products':products})
    with sqlite3.connect(OUT/'analytics.sqlite') as db:
        for name in ['monthly','category','stock_latest','store_performance','top_products']: export(pd.read_sql_query(f'SELECT * FROM {name}',db),name)
    latest=inventory[inventory.snapshot_date==inventory.snapshot_date.max()]
    metrics=dict(revenue=round(float(sales.revenue.sum()),2),profit=round(float(sales.profit.sum()),2),margin_pct=round(float(sales.profit.sum()/sales.revenue.sum()*100),2),units=int(sales.quantity.sum()),sales_lines=len(sales),latest_snapshot=latest.snapshot_date.max(),stock_units=int(latest.stock_on_hand.sum()),low_stock=int(latest.low_stock.sum()),stockouts=int(latest.stockout.sum()))
    (OUT/'metrics.json').write_text(json.dumps(metrics,indent=2)); print(json.dumps(metrics,indent=2)); return metrics
if __name__=='__main__': run()
