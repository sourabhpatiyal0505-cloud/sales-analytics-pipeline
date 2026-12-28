
import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Analytics Dashboard")
st.caption("Interactive Sales Performance Analysis")

# Load database
connection = sqlite3.connect("data/sales_database.db")
df = pd.read_sql_query("SELECT * FROM sales", connection)
connection.close()

df["order_date"] = pd.to_datetime(df["order_date"])

# Sidebar filters
st.sidebar.header("Sales Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["region"].unique()),
    default=sorted(df["region"].unique())
)

products = st.sidebar.multiselect(
    "Select Product",
    options=sorted(df["product"].unique()),
    default=sorted(df["product"].unique())
)

min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered_df = df[
    (df["region"].isin(regions)) &
    (df["product"].isin(products))
]

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["order_date"].dt.date >= start_date) &
        (filtered_df["order_date"].dt.date <= end_date)
    ]

# Dashboard KPIs
st.subheader("Sales Overview")

total_revenue = filtered_df["total_sales"].sum()
total_orders = filtered_df["order_id"].nunique()
total_quantity = filtered_df["quantity"].sum()

average_order = (
    total_revenue / total_orders
    if total_orders > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("Total Orders", total_orders)
col3.metric("Products Sold", total_quantity)
col4.metric("Average Order Value", f"₹{average_order:,.0f}")

st.divider()

# Regional analysis
st.subheader("Revenue by Region")

region_sales = filtered_df.groupby(
    "region"
)["total_sales"].sum()

st.bar_chart(region_sales)

# Product analysis
st.subheader("Revenue by Product")

product_sales = filtered_df.groupby(
    "product"
)["total_sales"].sum().sort_values(ascending=False)

st.bar_chart(product_sales)

# Transaction table
st.subheader("Sales Transactions")

st.dataframe(filtered_df, use_container_width=True)

st.success("Interactive Dashboard Loaded Successfully!")
