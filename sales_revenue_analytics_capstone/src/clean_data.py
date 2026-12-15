import pandas as pd
from config import RAW, PROCESSED

def clean_sales(input_path=RAW / "sales_transactions.csv"):
    df = pd.read_csv(input_path, parse_dates=["order_date"])
    df.columns = df.columns.str.strip().str.lower()
    df = df.drop_duplicates(subset=["order_id"])
    df["region"] = df["region"].fillna("Unknown")
    df["discount_pct"] = df["discount_pct"].fillna(0).clip(0, 0.80)
    df = df[df["quantity"] > 0].copy()
    df = df[df["unit_price"] >= 0].copy()
    df["revenue"] = (df["quantity"] * df["unit_price"] * (1-df["discount_pct"])).round(2)
    df["profit"] = (df["revenue"] - df["cost"]).round(2)
    df["profit_margin"] = (df["profit"] / df["revenue"].replace(0, pd.NA)).fillna(0)
    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED / "sales_clean.csv", index=False)
    return df

if __name__ == "__main__":
    cleaned = clean_sales()
    print(f"Saved {len(cleaned):,} clean rows to data/processed/sales_clean.csv")
