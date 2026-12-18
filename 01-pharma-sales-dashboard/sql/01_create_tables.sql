-- Staging tables for raw sales data
CREATE TABLE stg_sales (
    sale_id         INT,
    sale_date       DATE,
    product_code    VARCHAR(20),
    region_code     VARCHAR(10),
    quantity        INT,
    unit_price      DECIMAL(10,2)
);

CREATE TABLE stg_products (
    product_code    VARCHAR(20),
    product_name    VARCHAR(100),
    category        VARCHAR(50),
    therapeutic_area VARCHAR(50)
);

CREATE TABLE stg_regions (
    region_code     VARCHAR(10),
    region_name     VARCHAR(50),
    country         VARCHAR(50)
);
