"""
Compute weekly / monthly KPIs and write a consolidated KPI table
that Power BI consumes.
"""
import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
CONN = os.getenv("SQL_CONN")

KPIS = {
    "revenue_total": "SELECT SUM(revenue) AS value FROM fact_sales",
    "units_sold":    "SELECT SUM(quantity) AS value FROM fact_sales",
    "avg_order_value": "SELECT AVG(revenue) AS value FROM fact_sales",
    "revenue_mtd":   "SELECT SUM(revenue) AS value FROM fact_sales WHERE MONTH(sale_date)=MONTH(GETDATE()) AND YEAR(sale_date)=YEAR(GETDATE())",
    "revenue_ytd":   "SELECT SUM(revenue) AS value FROM fact_sales WHERE YEAR(sale_date)=YEAR(GETDATE())",
}

def main():
    engine = create_engine(CONN)
    rows = []
    with engine.begin() as conn:
        for name, sql in KPIS.items():
            value = conn.execute(text(sql)).scalar()
            rows.append({"kpi": name, "value": value})
    df = pd.DataFrame(rows)
    df["refreshed_at"] = pd.Timestamp.utcnow()
    df.to_sql("kpi_snapshot", engine, if_exists="replace", index=False)
    print(df)

if __name__ == "__main__":
    main()
