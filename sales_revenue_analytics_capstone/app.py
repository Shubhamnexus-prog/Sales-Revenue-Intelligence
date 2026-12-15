import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

import streamlit as st
import pandas as pd
import plotly.express as px
from config import PROCESSED
from clean_data import clean_sales

st.set_page_config(page_title="Sales Intelligence | Capstone", page_icon="📊", layout="wide")
st.title("📊 Sales & Revenue Intelligence")
st.caption("End-to-end analytics capstone | Synthetic portfolio dataset")

path = PROCESSED / "sales_clean.csv"
if not path.exists():
    with st.spinner("Preparing clean dataset..."):
        df = clean_sales()
else:
    df = pd.read_csv(path, parse_dates=["order_date"])

st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
categories = st.sidebar.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
date_min, date_max = df.order_date.min().date(), df.order_date.max().date()
date_range = st.sidebar.date_input("Order date range", value=(date_min, date_max),
                                   min_value=date_min, max_value=date_max)
filtered = df[df.region.isin(regions) & df.category.isin(categories)].copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[filtered.order_date.dt.date.between(date_range[0], date_range[1])]

revenue = filtered.revenue.sum()
profit = filtered.profit.sum()
margin = profit/revenue if revenue else 0
orders = filtered.order_id.nunique()
a,b,c,d = st.columns(4)
a.metric("Revenue", f"${revenue:,.0f}")
b.metric("Profit", f"${profit:,.0f}")
c.metric("Profit margin", f"{margin:.1%}")
d.metric("Orders", f"{orders:,}")

monthly = filtered.set_index("order_date").resample("MS").agg(revenue=("revenue","sum"),profit=("profit","sum")).reset_index()
left,right = st.columns(2)
with left:
    st.subheader("Monthly revenue trend")
    st.plotly_chart(px.line(monthly, x="order_date", y="revenue", markers=True), use_container_width=True)
with right:
    st.subheader("Revenue by category")
    cat = filtered.groupby("category", as_index=False).revenue.sum().sort_values("revenue",ascending=False)
    st.plotly_chart(px.bar(cat, x="category", y="revenue", color="category"), use_container_width=True)

left,right = st.columns(2)
with left:
    st.subheader("Regional performance")
    reg = filtered.groupby("region", as_index=False).agg(revenue=("revenue","sum"),profit=("profit","sum"))
    st.plotly_chart(px.bar(reg, x="region", y="revenue", color="profit"), use_container_width=True)
with right:
    st.subheader("Top 10 products")
    prod = filtered.groupby("product", as_index=False).revenue.sum().nlargest(10,"revenue")
    st.plotly_chart(px.bar(prod, x="revenue", y="product", orientation="h"), use_container_width=True)

st.subheader("Transaction explorer")
st.dataframe(filtered.sort_values("order_date",ascending=False), use_container_width=True)
st.download_button("Download filtered data", filtered.to_csv(index=False), "filtered_sales.csv", "text/csv")
