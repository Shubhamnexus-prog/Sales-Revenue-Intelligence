import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from config import RAW, PROCESSED, REPORTS
from clean_data import clean_sales

def run_eda():
    df = clean_sales()
    REPORTS.mkdir(exist_ok=True)
    profile = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "missing": df.isna().sum(),
        "unique": df.nunique()
    })
    profile.to_csv(REPORTS/"data_profile.csv")
    sns.set_theme()
    plt.figure(figsize=(10,5))
    sns.histplot(df["revenue"], bins=40, kde=True)
    plt.title("Order-line revenue distribution")
    plt.tight_layout()
    plt.savefig(REPORTS/"revenue_distribution.png", dpi=150)
    plt.close()
    monthly = df.groupby("order_month", as_index=False).revenue.sum()
    plt.figure(figsize=(12,5))
    sns.lineplot(data=monthly, x="order_month", y="revenue")
    plt.xticks(rotation=60)
    plt.title("Monthly revenue trend")
    plt.tight_layout()
    plt.savefig(REPORTS/"monthly_revenue.png", dpi=150)
    plt.close()
    corr = df[["quantity","unit_price","discount_pct","revenue","cost","profit"]].corr(numeric_only=True)
    plt.figure(figsize=(8,6))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Numeric feature correlation")
    plt.tight_layout()
    plt.savefig(REPORTS/"correlation_heatmap.png", dpi=150)
    plt.close()
    print(profile)
    print("EDA reports saved in reports/")

if __name__ == "__main__":
    run_eda()
