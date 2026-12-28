CREATE DATABASE Retail_Sales;
USE Retail_Sales;
CREATE TABLE sales (Order_ID VARCHAR(20) PRIMARY KEY,Customer_ID VARCHAR(20),Product VARCHAR(50),Category VARCHAR(50),Quantity INT,Unit_Price DECIMAL(12,2),
Order_Date DATE,Region VARCHAR(50),Payment_Method VARCHAR(50));
INSERT INTO sales (Order_ID,Customer_ID,Product,Category,Quantity,Unit_Price,Order_Date,Region,Payment_Method)
SELECT Order_ID,Customer_ID,Product,Category,Quantity,Unit_Price,STR_TO_DATE(NULLIF(TRIM(CAST(Order_Date AS CHAR)), ''),'%Y-%m-%d'),
Region,Payment_Method FROM cleaned_retail_dataset;
SELECT COUNT(*) AS Total_Records FROM sales;


SELECT COUNT(*) AS Total_Records FROM cleaned_retail_dataset;

SELECT Order_ID, Order_Date
FROM cleaned_retail_dataset
WHERE STR_TO_DATE(Order_Date, '%Y-%m-%d') IS NULL
AND Order_Date IS NOT NULL;

INSERT INTO sales (Order_ID,Customer_ID,Product,Category,Quantity,Unit_Price,Order_Date,Region,Payment_Method)
SELECT Order_ID,Customer_ID,Product,Category,Quantity,Unit_Price,STR_TO_DATE(NULLIF(TRIM(CAST(Order_Date AS CHAR)), ''),'%Y-%m-%d'),
Region,Payment_Method FROM cleaned_retail_dataset;


SELECT COUNT(*) AS Total_Records
FROM sales;

SELECT Order_ID,Product,Unit_Price FROM sales WHERE Unit_Price IS NULL OR Unit_Price <= 0;

SELECT *FROM sales LIMIT 10;

-- Q.3;
SELECT ROUND(SUM(Quantity * Unit_Price), 2) AS Total_Revenue,COUNT(DISTINCT Order_ID)AS Total_Orders
FROM sales WHERE Quantity > 0 AND Unit_Price >= 0;

-- Q.4
SELECT DATE_FORMAT(Order_Date, '%Y-%m') AS Month,Category,SUM(Quantity * Unit_Price) AS Revenue,COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales GROUP BY DATE_FORMAT(Order_Date, '%Y-%m'),Category ORDER BY Month, Revenue DESC;

-- Q.5
SELECT Product,SUM(Quantity * Unit_Price) AS Total_Revenue,RANK() OVER (ORDER BY SUM(Quantity * Unit_Price) DESC)
 AS Revenue_Rank FROM sales GROUP BY Product ORDER BY Revenue_Rank;



