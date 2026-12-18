-- Dimensional model (star schema)
CREATE TABLE dim_product (
    product_key     INT IDENTITY(1,1) PRIMARY KEY,
    product_code    VARCHAR(20) UNIQUE,
    product_name    VARCHAR(100),
    category        VARCHAR(50),
    therapeutic_area VARCHAR(50)
);

CREATE TABLE dim_region (
    region_key      INT IDENTITY(1,1) PRIMARY KEY,
    region_code     VARCHAR(10) UNIQUE,
    region_name     VARCHAR(50),
    country         VARCHAR(50)
);

CREATE TABLE dim_date (
    date_key        INT PRIMARY KEY,
    full_date       DATE,
    year            INT,
    quarter         INT,
    month           INT,
    month_name      VARCHAR(20)
);

CREATE TABLE fact_sales (
    sale_id         INT PRIMARY KEY,
    date_key        INT REFERENCES dim_date(date_key),
    product_key     INT REFERENCES dim_product(product_key),
    region_key      INT REFERENCES dim_region(region_key),
    quantity        INT,
    unit_price      DECIMAL(10,2),
    revenue         AS (quantity * unit_price) PERSISTED
);
