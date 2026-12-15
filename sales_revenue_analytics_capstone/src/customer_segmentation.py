import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from config import PROCESSED, REPORTS

def segment_customers(path=PROCESSED/"sales_clean.csv", n_clusters=4):
    df = pd.read_csv(path, parse_dates=["order_date"])
    snapshot = df["order_date"].max() + pd.Timedelta(days=1)
    rfm = df.groupby("customer_id").agg(
        recency=("order_date", lambda x: (snapshot-x.max()).days),
        frequency=("order_id","nunique"),
        monetary=("revenue","sum")
    ).reset_index()
    features = rfm[["recency","frequency","monetary"]].copy()
    features["monetary"] = features["monetary"].clip(lower=0)
    scaled = StandardScaler().fit_transform(features)
    model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    rfm["cluster"] = model.fit_predict(scaled)
    REPORTS.mkdir(exist_ok=True)
    rfm.to_csv(REPORTS/"customer_segments.csv", index=False)
    return rfm

if __name__ == "__main__":
    result = segment_customers()
    print(result.groupby("cluster")[["recency","frequency","monetary"]].mean().round(1))
