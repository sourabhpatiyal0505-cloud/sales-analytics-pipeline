
import sqlite3
import pandas as pd

def save_to_database(df):

    # Connect to SQLite database
    connection = sqlite3.connect(
        "data/sales_database.db"
    )

    # Save data into SQL table
    df.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    print("Data saved to SQLite database!")

    connection.close()
