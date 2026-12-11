from pathlib import Path
import numpy as np
import pandas as pd
BASE=Path(__file__).resolve().parent; RAW=BASE/'data/raw'
def generate():
    RAW.mkdir(parents=True,exist_ok=True); rng=np.random.default_rng(46)
    items={'Laptop':(3200,2200),'Smartphone':(1800,1250),'Monitor':(850,530),'Headphones':(240,110),'Keyboard':(120,65),'Tablet':(1100,700)}
    products=pd.DataFrame([dict(product_id=f'P{i+1:03}',category=cat,product=f'{cat} {model}',unit_price=price+model*50,unit_cost=cost+model*25,reorder_level=12+model*3) for i,(cat,model,price,cost) in enumerate((cat,m,p,c) for cat,(p,c) in items.items() for m in range(1,5))])
    stores=['Dubai','Abu Dhabi','Sharjah']; dates=pd.date_range('2025-01-01','2025-12-31'); rows=[]
    for i in range(2400):
        p=products.iloc[int(rng.integers(len(products)))]; rows.append(dict(sale_id=f'S{i+1:05}',date=str(rng.choice(dates.to_numpy()))[:10],store=rng.choice(stores),product_id=p.product_id,quantity=int(rng.integers(1,5)),discount_pct=float(rng.choice([0,.05,.10,.15]))))
    sales=pd.DataFrame(rows); bad=sales.iloc[0].copy(); bad['sale_id']='BAD001'; bad['quantity']=-2
    sales=pd.concat([sales,sales.iloc[:12],pd.DataFrame([bad])],ignore_index=True); sales.loc[2,'store']=' dubai '
    inv=[]
    for d in pd.date_range('2025-01-31','2025-12-31',freq='ME'):
        for store in stores:
            for p in products.itertuples(): inv.append(dict(snapshot_date=d.date().isoformat(),store=store,product_id=p.product_id,stock_on_hand=int(rng.integers(0,90))))
    for name,df in [('products',products),('sales',sales),('inventory',pd.DataFrame(inv))]: df.to_csv(RAW/f'{name}.csv',index=False)
if __name__=='__main__': generate()
