# Electronics Retail Sales & Inventory Analysis

**Fasal Rahman P | Data Analytics Portfolio**  
Python · Pandas · SQL · SQLite · Excel · Streamlit · Power BI build guide

This is a reconstructed portfolio demonstration based on the project description, using fully synthetic data generated with a fixed seed. No real business or employee data is used.

## Business objective
Retail sales, gross profitability, product performance and inventory monitoring.

## Data model and quality
Sales: one line per sale ID. Inventory: one product/store/month-end snapshot. Products: one product ID.
The generator deliberately adds duplicate rows, inconsistent text casing and an invalid record. The pipeline normalizes values, removes duplicate keys, quarantines invalid records, joins dimensions, calculates metrics and writes an auditable row reconciliation. `outputs/quality.json` shows input, accepted, rejected and duplicate counts. `outputs/rejected_*.csv` records rejected input rows. SQL views independently aggregate cleaned data.

## Findings (synthetic data only)
Revenue AED 7,321,031; gross profit AED 2,177,216; gross margin 29.74%; 5,946 units sold. Latest stock snapshot: 2,899 units, 21 product-store combinations at or below reorder level. Prioritize reorder review and investigate product-level profitability.

## Quick start (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe generate_data.py
.\.venv\Scripts\python.exe pipeline.py
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py
```
Open http://localhost:8501. On macOS/Linux, substitute `.venv/bin/python`. To use SQL, open `outputs/analytics.sqlite` with SQLite or a database browser and query the views in `analysis.sql`.

## Deliverables
- `generate_data.py`: reproducible data generation
- `pipeline.py`: cleaning, ETL, metrics and SQL database generation
- `analysis.sql`: reusable SQLite views
- `app.py`: interactive Streamlit dashboard with filters and CSV download
- `data/raw/` and `data/clean/`: synthetic inputs and prepared tables
- `outputs/`: CSV reports, JSON quality/metrics and regenerated report assets; SQLite database is regenerated and ignored in Git
- `powerbi/BUILD_GUIDE.md`: DAX measures and model/report instructions
- `tests/`: four automated data reconciliation tests
- `.github/workflows/tests.yml`: automated pipeline and tests on push/PR

## Assumptions and limitations
Fictional 2025 data, no tax, returns or operating overhead; gross profit is not net profit. Stock is a snapshot; never aggregate on-hand quantity across time. Independent synthetic inventory snapshots do not form an inventory movement ledger. Native Power BI PBIX is not included. Local ETL and SQL tests passed; GitHub Actions must run after upload. Browser-based Streamlit validation is separate.
