"""
Refresh staging tables from source CSVs into SQL Server.
"""
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

CONN = os.getenv("SQL_CONN", "mssql+pyodbc://user:pass@localhost/pharma_bi?driver=ODBC+Driver+17+for+SQL+Server")
DATA_DIR = "../data"

def load_csv_to_table(engine, csv_name, table_name):
    df = pd.read_csv(f"{DATA_DIR}/{csv_name}")
    df.to_sql(table_name, engine, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into {table_name}")

def main():
    engine = create_engine(CONN)
    load_csv_to_table(engine, "sales.csv", "stg_sales")
    load_csv_to_table(engine, "products.csv", "stg_products")
    load_csv_to_table(engine, "regions.csv", "stg_regions")
    print("Refresh complete.")

if __name__ == "__main__":
    main()
