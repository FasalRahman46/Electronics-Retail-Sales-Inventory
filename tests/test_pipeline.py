import json, sqlite3
from pathlib import Path
import pandas as pd
BASE=Path(__file__).resolve().parents[1]
def test_quality_reconciliation():
    q=json.loads((BASE/'outputs/quality.json').read_text()); assert q['input_rows']==q['accepted']+q['rejected']+q['duplicates_removed']; assert q['accepted']==2400 and q['duplicates_removed']==12 and q['rejected']==1
def test_gross_profit():
    s=pd.read_csv(BASE/'data/clean/sales.csv'); assert s.sale_id.is_unique; assert ((s.revenue-s.cost-s.profit).abs()<0.011).all(); assert (s.quantity>0).all()
def test_inventory_grain():
    i=pd.read_csv(BASE/'data/clean/inventory.csv'); assert not i.duplicated(['snapshot_date','store','product_id']).any(); assert (i.low_stock==(i.stock_on_hand<=i.reorder_level)).all()
def test_sql_ties_to_python():
    m=json.loads((BASE/'outputs/metrics.json').read_text()); db=sqlite3.connect(BASE/'outputs/analytics.sqlite'); assert abs(db.execute('SELECT SUM(revenue) FROM monthly').fetchone()[0]-m['revenue'])<.01; assert db.execute('SELECT COUNT(*) FROM stock_latest').fetchone()[0]==72; db.close()
