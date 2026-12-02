show databases;
use retail_sales;
show tables;


CREATE TABLE RetailSales (
    Order_ID VARCHAR(20),
    Order_Date DATE,
    Customer_ID VARCHAR(20),
    Customer_Segment VARCHAR(30),
    Product VARCHAR(100),
    Category VARCHAR(50),
    Region VARCHAR(30),
    City VARCHAR(50),
    Quantity INT,
    Unit_Price DECIMAL(12,2),
    Discount DECIMAL(5,2),
    Sales DECIMAL(12,2),
    Profit DECIMAL(12,2),
    Year INT,
    Month VARCHAR(20),
    Quarter VARCHAR(5),
    Profit_Margin DECIMAL(8,2),
    Order_Value DECIMAL(12,2)
);
SELECT COUNT(*) AS Total_Rows
FROM RetailSales ;
-- 1. Total revenue and profit
SELECT
    SUM(Sales) AS Total_Revenue,
    SUM(Profit) AS Total_Profit
FROM RetailSales;

-- 2. Total orders and customers
SELECT
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    SUM(Quantity) AS Units_Sold
FROM RetailSales;

-- 3. Average order value
SELECT
    SUM(Sales) / NULLIF(COUNT(DISTINCT Order_ID), 0)
        AS Average_Order_Value
FROM RetailSales;

-- 4. Overall profit margin
SELECT
    100.0 * SUM(Profit) / NULLIF(SUM(Sales), 0)
        AS Profit_Margin_Percent
FROM RetailSales;

-- 5. Sales by category
SELECT
    Category,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit
FROM RetailSales
GROUP BY Category
ORDER BY Revenue DESC;

-- 6. Sales by region
SELECT
    Region,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit
FROM RetailSales
GROUP BY Region
ORDER BY Revenue DESC;

-- 7. Monthly sales (MySQL)
SELECT
    DATE_FORMAT(Order_Date, '%Y-%m') AS Sales_Month,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit
FROM RetailSales
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Sales_Month;

-- 8. Top 10 products
SELECT
    Product,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit,
    SUM(Quantity) AS Units_Sold
FROM RetailSales
GROUP BY Product
ORDER BY Revenue DESC
LIMIT 10;

-- 9. Top customers by revenue
SELECT
    Customer_ID,
    SUM(Sales) AS Customer_Revenue,
    COUNT(DISTINCT Order_ID) AS Orders
FROM RetailSales
GROUP BY Customer_ID
ORDER BY Customer_Revenue DESC
LIMIT 10;

-- 10. Profit margin by product
SELECT
    Product,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit,
    100.0 * SUM(Profit) / NULLIF(SUM(Sales), 0)
        AS Profit_Margin_Percent
FROM RetailSales
GROUP BY Product
ORDER BY Profit_Margin_Percent DESC;

-- 11. Performance by customer segment
SELECT
    Customer_Segment,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit,
    COUNT(DISTINCT Customer_ID) AS Customers
FROM RetailSales
GROUP BY Customer_Segment
ORDER BY Revenue DESC;

-- 12. Sales and profit by discount level
SELECT
    Discount,
    SUM(Sales) AS Revenue,
    SUM(Profit) AS Profit,
    AVG(Profit) AS Average_Line_Profit
FROM RetailSales
GROUP BY Discount
ORDER BY Discount;
