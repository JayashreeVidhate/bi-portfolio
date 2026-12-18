"""
Run SQL validation rules, log results, raise alerts on failures.
"""
import os
import pandas as pd
from datetime import datetime
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
CONN = os.getenv("SQL_CONN")

RULES_FILE = "../sql/validations.sql"

def run_rules():
    engine = create_engine(CONN)
    with open(RULES_FILE) as f:
        statements = [s.strip() for s in f.read().split(";") if s.strip() and not s.strip().startswith("--")]

    results = []
    with engine.begin() as conn:
        for stmt in statements:
            df = pd.read_sql(text(stmt), conn)
            if not df.empty:
                results.append(df.iloc[0].to_dict())

    results_df = pd.DataFrame(results)
    results_df["run_timestamp"] = datetime.utcnow()
    results_df.to_sql("dq_results", engine, if_exists="append", index=False)

    failed = results_df[results_df["failed_rows"] > 0]
    if not failed.empty:
        print("ALERT: Data quality failures detected:")
        print(failed)
    else:
        print("All data quality checks passed.")

if __name__ == "__main__":
    run_rules()
