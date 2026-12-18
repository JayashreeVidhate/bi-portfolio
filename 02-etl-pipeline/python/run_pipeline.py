"""
Simple ETL pipeline: CSV + API → SQL Server staging → cleaned mart.
"""
import os
import pandas as pd
import requests
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()
CONN = os.getenv("SQL_CONN")
API_URL = os.getenv("API_URL", "https://api.example.com/v1/transactions")

def extract_csv(path):
    return pd.read_csv(path)

def extract_api(url):
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    return pd.DataFrame(r.json())

def transform(df):
    df = df.drop_duplicates()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df

def load(df, table, engine):
    df.to_sql(table, engine, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into {table}")

def main():
    engine = create_engine(CONN)
    csv_df = transform(extract_csv("../data/orders.csv"))
    load(csv_df, "stg_orders", engine)
    try:
        api_df = transform(extract_api(API_URL))
        load(api_df, "stg_transactions", engine)
    except Exception as e:
        print(f"API source skipped: {e}")

if __name__ == "__main__":
    main()
