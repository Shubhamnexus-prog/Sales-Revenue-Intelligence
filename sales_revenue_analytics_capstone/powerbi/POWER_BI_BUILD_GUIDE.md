# Power BI Desktop — Build the Executive Dashboard

A `.pbix` file must be created and saved in Power BI Desktop. This project includes the source data, model design, DAX measures and build instructions; it does not fabricate a PBIX binary.

## 1. Load data
Use **Get Data → Text/CSV** and import:
- `data/processed/sales_clean.csv`
- `data/raw/customers.csv`

Set data types: order_date = Date; quantity = Whole number; unit_price/revenue/cost/profit = Decimal number; discount_pct/profit_margin = Decimal number.

## 2. Model
Create relationship:
- `Customers[customer_id]` (one) → `Sales[customer_id]` (many)
- Cross-filter direction: Single
- Mark a proper Date table as the date table and relate `Date[Date]` → `Sales[order_date]`.

Recommended star schema for a production extension:
- FactSales
- DimDate
- DimCustomer
- DimProduct
- DimRegion
- DimChannel

## 3. DAX measures
```dax
Total Revenue = SUM(Sales[revenue])

Total Profit = SUM(Sales[profit])

Profit Margin = DIVIDE([Total Profit], [Total Revenue], 0)

Total Orders = DISTINCTCOUNT(Sales[order_id])

Total Customers = DISTINCTCOUNT(Sales[customer_id])

Units Sold = SUM(Sales[quantity])

Average Order Value = DIVIDE([Total Revenue], [Total Orders], 0)

Revenue YTD = TOTALYTD([Total Revenue], 'Date'[Date])

Previous Month Revenue =
CALCULATE([Total Revenue], DATEADD('Date'[Date], -1, MONTH))

MoM Revenue Growth % =
DIVIDE([Total Revenue] - [Previous Month Revenue], [Previous Month Revenue])

Revenue Previous Year =
CALCULATE([Total Revenue], SAMEPERIODLASTYEAR('Date'[Date]))

YoY Revenue Growth % =
DIVIDE([Total Revenue] - [Revenue Previous Year], [Revenue Previous Year])
```

## 4. Dashboard pages
### Page 1 — Executive Overview
Cards: Total Revenue, Total Profit, Profit Margin, Total Orders, Average Order Value.
Charts: monthly revenue/profit trend, revenue by region, revenue by category.
Slicers: date, region, category, channel.

### Page 2 — Product & Profitability
Charts: top 10 products by revenue, bottom 10 by profit, category margin, discount band vs margin.
Business question: which products generate sales but weak profit?

### Page 3 — Customer Insights
Charts: customer segment revenue, loyalty tier, acquisition source, customer frequency distribution.
Business question: which customer groups create the most value?

### Page 4 — Regional & Channel Analysis
Charts: region revenue/profit, channel mix, segment by region matrix.
Business question: where should management investigate growth or margin differences?

## 5. Quality checks
- Reconcile Power BI total revenue to Python and SQL totals.
- Check date filters and slicers.
- Confirm profit margin is calculated as total profit / total revenue, not an average of row margins.
- Document synthetic data and assumptions.
