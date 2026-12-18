# Automated KPI Reporting

Python-automated weekly and monthly KPI reporting pushed to a Power BI dashboard with drill-down filters and modular layouts. Standardized KPI definitions across Sales, Finance, and Operations.

## Screenshots
_Add `screenshots/kpi_dashboard.png` here._

## Tech Stack
- Python (data refresh, scheduling)
- Power BI (dashboard, drill-downs)
- Power Automate / cron (scheduling)

## KPI Catalog
| KPI | Owner | Definition |
|---|---|---|
| Revenue (gross) | Finance | SUM(fact_sales.revenue) |
| Units Sold | Sales | SUM(fact_sales.quantity) |
| Avg Order Value | Sales | Revenue / # orders |
| Fulfilment Rate | Operations | shipped / ordered |
| YoY Growth % | Finance | (curr - prior) / prior |

## How to Run
1. Configure `.env` with DB + Power BI workspace.
2. `python python/refresh_kpis.py` (or schedule via cron / Task Scheduler).
3. Open `powerbi/kpi_dashboard.pbix` → refresh.
