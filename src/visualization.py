
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os


def create_visualizations():

    os.makedirs("dashboard", exist_ok=True)

    connection = sqlite3.connect(
        "data/sales_database.db"
    )

    # Revenue by Region
    region_data = pd.read_sql_query(
        """
        SELECT region, SUM(total_sales) AS revenue
        FROM sales
        GROUP BY region
        ORDER BY revenue DESC
        """,
        connection
    )

    plt.figure(figsize=(9, 5))
    plt.bar(
        region_data["region"],
        region_data["revenue"]
    )
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue (INR)")
    plt.tight_layout()
    plt.savefig("dashboard/revenue_by_region.png")
    plt.close()

    # Revenue by Product
    product_data = pd.read_sql_query(
        """
        SELECT product, SUM(total_sales) AS revenue
        FROM sales
        GROUP BY product
        ORDER BY revenue DESC
        """,
        connection
    )

    plt.figure(figsize=(10, 5))
    plt.bar(
        product_data["product"],
        product_data["revenue"]
    )
    plt.title("Revenue by Product")
    plt.xlabel("Product")
    plt.ylabel("Revenue (INR)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig("dashboard/revenue_by_product.png")
    plt.close()

    connection.close()

    print("Sales charts created successfully!")
