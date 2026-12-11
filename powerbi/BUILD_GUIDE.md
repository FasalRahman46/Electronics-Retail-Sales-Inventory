# Power BI build guide
Import `data/clean/sales.csv` as Sales and `data/clean/inventory.csv` as Inventory. Use a separate Date table for sales; for inventory, select a single snapshot date. For cross-filtering, use shared Store and Product dimensions with one-to-many relationships to each fact table (do not join the facts directly). Set dates to Date and amounts to Fixed decimal; AED formatting.

## DAX measures
```dax
Revenue = SUM(Sales[revenue])
Gross Profit = SUM(Sales[profit])
Gross Margin = DIVIDE([Gross Profit], [Revenue])
Units Sold = SUM(Sales[quantity])
Stock Units = IF(HASONEVALUE(Inventory[snapshot_date]), SUM(Inventory[stock_on_hand]), BLANK())
Low Stock = IF(HASONEVALUE(Inventory[snapshot_date]), SUM(Inventory[low_stock]), BLANK())
Stockouts = IF(HASONEVALUE(Inventory[snapshot_date]), SUM(Inventory[stockout]), BLANK())
```

Page 1: cards Revenue, Gross Profit, Gross Margin and Units Sold; monthly revenue/profit line chart; category and store bars; product table. Page 2: single-select snapshot slicer; stock units, low stock and stockouts cards; table product/store/on hand/reorder. Apply shared product/store slicers as needed. Check the unfiltered totals against `outputs/metrics.json`; use 2025-12-31 for stock. Save your report as PBIX in Power BI Desktop. A native PBIX is not supplied.
