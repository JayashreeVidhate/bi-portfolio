# Source-to-Target Mapping

| Source | Source Field | Target Table | Target Column | Transformation |
|---|---|---|---|---|
| orders.csv | OrderID | dim_order | order_id | cast to INT |
| orders.csv | CustomerName | dim_customer | customer_name | trim, title-case |
| orders.csv | OrderDate | fact_sales | date_key | date → yyyymmdd key |
| API /transactions | txn_amount | fact_sales | amount | round to 2 decimals |
| API /transactions | currency | fact_sales | currency | upper-case |
