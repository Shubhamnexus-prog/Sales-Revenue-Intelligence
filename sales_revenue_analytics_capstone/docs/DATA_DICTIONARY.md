# Data Dictionary

## sales_transactions.csv
| Field | Description | Type |
|---|---|---|
| order_id | Unique transaction/order identifier | string |
| order_date | Transaction date | date |
| customer_id | Customer key | string |
| region | Sales region (some intentionally missing) | category |
| customer_segment | Consumer, Corporate, Small Business | category |
| sales_channel | Online, Retail Store, Marketplace | category |
| category | Product category | category |
| product | Product name | category |
| quantity | Units sold (invalid zero values intentionally included for cleaning practice) | integer |
| unit_price | Unit price before discount | decimal |
| discount_pct | Discount as decimal fraction | decimal |
| revenue | Net revenue after discount | decimal |
| cost | Product cost | decimal |
| profit | Revenue less cost | decimal |

## customers.csv
| Field | Description |
|---|---|
| customer_id | Customer key |
| signup_date | Customer registration date |
| loyalty_tier | Bronze, Silver, Gold, Platinum |
| acquisition_source | Organic Search, Paid Ads, Referral, Email, Social |

**Dataset note:** All data is synthetic and generated for this portfolio project. Do not present it as real employer/client data.
