# Pharma Sales & KPI BI Dashboard

End-to-end Business Intelligence solution for tracking multi-product pharmaceutical sales across regions, built on Microsoft SQL Server and Power BI.

## Screenshots
_Add `screenshots/dashboard_overview.png` here._

## Tech Stack
- Microsoft SQL Server (staging + star-schema data model)
- Power Query (ETL transformations)
- Power BI Desktop (dashboard + DAX measures)
- Python (optional data refresh automation)

## Architecture
```
Raw CSV sources → SQL Server Staging → Dimensional Model (Star Schema) → Power BI
```

## Key Features
- Revenue, units sold, and regional KPIs
- DAX measures: YoY growth, rolling averages, product-mix analysis, running totals
- Documented data model, refresh logic, and KPI definitions

## Folder Contents
- `sql/` — table creation and dimensional model scripts
- `python/` — optional data refresh script
- `powerbi/` — `.pbix` dashboard file (add after build)
- `data/` — sample input CSVs
- `screenshots/` — dashboard preview images

## How to Run
1. Run SQL scripts in `/sql/` in order (`01_` → `02_` → `03_`)
2. Open `/powerbi/dashboard.pbix` in Power BI Desktop
3. Update the data source connection to your local SQL Server
4. Refresh
