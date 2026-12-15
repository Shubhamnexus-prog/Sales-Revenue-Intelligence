-- SQL Server: create database and load the cleaned CSV using Import Flat File
CREATE DATABASE SalesAnalytics;
GO
USE SalesAnalytics;
GO
CREATE TABLE dbo.Sales (
    order_id VARCHAR(20) NOT NULL PRIMARY KEY,
    order_date DATE NOT NULL,
    customer_id VARCHAR(20) NOT NULL,
    region VARCHAR(30),
    customer_segment VARCHAR(30),
    sales_channel VARCHAR(30),
    category VARCHAR(50),
    product VARCHAR(100),
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    discount_pct DECIMAL(5,4),
    revenue DECIMAL(14,2) NOT NULL,
    cost DECIMAL(14,2) NOT NULL,
    profit DECIMAL(14,2) NOT NULL,
    profit_margin DECIMAL(9,4),
    order_year INT,
    order_month VARCHAR(7),
    quarter VARCHAR(2)
);
GO
