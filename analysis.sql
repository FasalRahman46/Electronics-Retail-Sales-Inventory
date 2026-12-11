-- AED; profit is gross profit, excluding overhead and tax.
DROP VIEW IF EXISTS monthly;
CREATE VIEW monthly AS SELECT month, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit, SUM(quantity) AS units FROM sales GROUP BY month ORDER BY month;
DROP VIEW IF EXISTS category;
CREATE VIEW category AS SELECT category, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit, ROUND(100.0*SUM(profit)/NULLIF(SUM(revenue),0),2) AS margin_pct FROM sales GROUP BY category ORDER BY revenue DESC;
DROP VIEW IF EXISTS store_performance;
CREATE VIEW store_performance AS SELECT store, ROUND(SUM(revenue),2) AS revenue, ROUND(SUM(profit),2) AS profit FROM sales GROUP BY store ORDER BY revenue DESC;
DROP VIEW IF EXISTS top_products;
CREATE VIEW top_products AS SELECT product, SUM(quantity) AS units, ROUND(SUM(revenue),2) AS revenue FROM sales GROUP BY product ORDER BY revenue DESC;
DROP VIEW IF EXISTS stock_latest;
CREATE VIEW stock_latest AS SELECT store, product_id, product, category, stock_on_hand, reorder_level, low_stock, stockout, stock_value FROM inventory WHERE snapshot_date=(SELECT MAX(snapshot_date) FROM inventory) ORDER BY low_stock DESC, stock_on_hand;
