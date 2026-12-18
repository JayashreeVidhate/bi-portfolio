# Key DAX Measures

```DAX
Total Revenue = SUM(fact_sales[revenue])

Revenue YoY % = 
VAR CurrentYear = [Total Revenue]
VAR PriorYear = CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(dim_date[full_date]))
RETURN DIVIDE(CurrentYear - PriorYear, PriorYear)

Rolling 3M Revenue = 
CALCULATE([Total Revenue],
    DATESINPERIOD(dim_date[full_date], MAX(dim_date[full_date]), -3, MONTH))

Running Total Revenue = 
CALCULATE([Total Revenue],
    FILTER(ALLSELECTED(dim_date), dim_date[full_date] <= MAX(dim_date[full_date])))

Product Mix % = DIVIDE([Total Revenue], CALCULATE([Total Revenue], ALL(dim_product)))
```
