-- Data quality rule set

-- 1. Null check
SELECT 'fact_sales.quantity NULL' AS rule_name, COUNT(*) AS failed_rows
FROM fact_sales WHERE quantity IS NULL;

-- 2. Referential integrity
SELECT 'fact_sales → dim_product orphan' AS rule_name, COUNT(*) AS failed_rows
FROM fact_sales f
LEFT JOIN dim_product p ON f.product_key = p.product_key
WHERE p.product_key IS NULL;

-- 3. Range check
SELECT 'fact_sales.unit_price out of range' AS rule_name, COUNT(*) AS failed_rows
FROM fact_sales WHERE unit_price < 0 OR unit_price > 10000;

-- 4. Duplicate detection
SELECT 'fact_sales.sale_id duplicates' AS rule_name, COUNT(*) AS failed_rows
FROM (SELECT sale_id FROM fact_sales GROUP BY sale_id HAVING COUNT(*) > 1) d;

-- 5. Freshness
SELECT 'fact_sales freshness (>7 days)' AS rule_name,
    CASE WHEN DATEDIFF(DAY, MAX(sale_date), GETDATE()) > 7 THEN 1 ELSE 0 END AS failed_rows
FROM fact_sales;
