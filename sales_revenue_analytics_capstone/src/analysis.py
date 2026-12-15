import pandas as pd
from config import PROCESSED, REPORTS

def build_analysis(path=PROCESSED / "sales_clean.csv"):
    df = pd.read_csv(path, parse_dates=["order_date"])
    REPORTS.mkdir(exist_ok=True)
    kpis = pd.DataFrame([{
        "total_revenue": df.revenue.sum(),
        "total_profit": df.profit.sum(),
        "profit_margin": df.profit.sum()/df.revenue.sum(),
        "orders": df.order_id.nunique(),
        "customers": df.customer_id.nunique(),
        "avg_order_value": df.groupby("order_id").revenue.sum().mean()
    }])
    kpis.to_csv(REPORTS/"kpi_summary.csv", index=False)
    monthly = df.groupby("order_month", as_index=False).agg(
        revenue=("revenue","sum"), profit=("profit","sum"),
        orders=("order_id","nunique"), units=("quantity","sum"))
    monthly.to_csv(REPORTS/"monthly_performance.csv", index=False)
    region = df.groupby("region", as_index=False).agg(
        revenue=("revenue","sum"), profit=("profit","sum"),
        orders=("order_id","nunique"))
    region["profit_margin"] = region.profit/region.revenue
    region.to_csv(REPORTS/"regional_performance.csv", index=False)
    category = df.groupby("category", as_index=False).agg(
        revenue=("revenue","sum"), profit=("profit","sum"),
        units=("quantity","sum"))
    category["profit_margin"] = category.profit/category.revenue
    category.to_csv(REPORTS/"category_performance.csv", index=False)
    products = df.groupby("product", as_index=False).agg(
        revenue=("revenue","sum"), profit=("profit","sum"),
        units=("quantity","sum")).sort_values("revenue", ascending=False)
    products.to_csv(REPORTS/"product_performance.csv", index=False)
    return kpis, monthly, region, category, products

if __name__ == "__main__":
    results = build_analysis()
    print(results[0].to_string(index=False))
