# End-to-End ETL Pipeline

ETL workflow ingesting CSV and API sources into a SQL Server relational model, surfaced via Power BI.

## Screenshots
_Add `screenshots/pipeline_diagram.png` here._

## Tech Stack
- Python (extraction + orchestration)
- SQL Server (staging + conformed model)
- Power Query (final transformations)
- Power BI (reporting layer)

## Architecture
```
CSV + REST API → Python Extractor → SQL Server Staging → Power Query → Power BI
```

## Key Features
- Multiple source ingestion (CSV + API)
- Conformed dimensions across sources
- Documented source-to-target mappings
- Idempotent loads (safe to re-run)

## How to Run
1. Set `.env` with `SQL_CONN` and `API_URL`
2. `python python/run_pipeline.py`
3. Open `powerbi/report.pbix` and refresh
