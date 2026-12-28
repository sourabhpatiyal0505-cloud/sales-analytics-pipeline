
import sqlite3
import pandas as pd

def run_sales_analysis():

    connection = sqlite3.connect(
        "data/sales_database.db"
    )

    # 1. Total Sales
    total_sales = pd.read_sql_query(
        """
        SELECT SUM(total_sales) AS total_revenue
        FROM sales
        """,
        connection
    )

    print("\nTOTAL REVENUE")
    print(total_sales)

    # 2. Sales by Region
    region_sales = pd.read_sql_query(
        """
        SELECT region,
               SUM(total_sales) AS revenue
        FROM sales
        GROUP BY region
        ORDER BY revenue DESC
        """,
        connection
    )

    print("\nSALES BY REGION")
    print(region_sales)

    # 3. Sales by Product
    product_sales = pd.read_sql_query(
        """
        SELECT product,
               SUM(total_sales) AS revenue
        FROM sales
        GROUP BY product
        ORDER BY revenue DESC
        """,
        connection
    )

    print("\nSALES BY PRODUCT")
    print(product_sales)

    connection.close()
