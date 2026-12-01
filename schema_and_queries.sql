
-- SQLite schema for the sales analytics project
CREATE TABLE IF NOT EXISTS sales (
    Order_ID TEXT PRIMARY KEY,
    Order_Date TEXT,
    Customer_ID TEXT,
    Region TEXT,
    Category TEXT,
    Product TEXT,
    Quantity INTEGER,
    Unit_Price REAL,
    Discount REAL,
    Sales REAL,
    Year_Month TEXT,
    Profit_Estimate REAL
);

-- Run these queries after main.py creates output/sales_analytics.db.
-- 1. Overall KPIs
SELECT COUNT(*) AS total_orders, ROUND(SUM(Sales), 2) AS total_revenue,
       ROUND(AVG(Sales), 2) AS average_order_value
FROM sales;

-- 2. Revenue by region
SELECT Region, ROUND(SUM(Sales), 2) AS revenue
FROM sales GROUP BY Region ORDER BY revenue DESC;

-- 3. Revenue by product category
SELECT Category, ROUND(SUM(Sales), 2) AS revenue
FROM sales GROUP BY Category ORDER BY revenue DESC;

-- 4. Monthly revenue trend
SELECT Year_Month, ROUND(SUM(Sales), 2) AS revenue
FROM sales GROUP BY Year_Month ORDER BY Year_Month;

-- 5. Best-selling products by quantity
SELECT Product, SUM(Quantity) AS units_sold
FROM sales GROUP BY Product ORDER BY units_sold DESC LIMIT 10;

-- 6. Orders with higher-than-average sales
SELECT Order_ID, Region, Category, Sales
FROM sales
WHERE Sales > (SELECT AVG(Sales) FROM sales)
ORDER BY Sales DESC;
