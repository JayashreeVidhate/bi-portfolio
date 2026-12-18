# Data Quality & Validation Framework

Lightweight data quality framework running SQL-based validation rules across multiple tables, scheduled via Python, with a Power BI monitoring report.

## Screenshots
_Add `screenshots/dq_dashboard.png` here._

## Tech Stack
- SQL (validation rules)
- Python (scheduler + alerting)
- Power BI (monitoring report)

## Validation Rule Categories
- Null checks on required columns
- Referential integrity (FK orphans)
- Range checks (values within business limits)
- Duplicate detection
- Freshness (max date within threshold)

## How to Run
1. Load `sql/validations.sql` into your SQL Server.
2. Configure DB connection in `.env`.
3. `python python/run_validations.py` — logs results to `dq_results` table.
4. Open `powerbi/dq_monitor.pbix` and refresh.
