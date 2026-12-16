# Retail Sales SQL Analytics

A reproducible analyst workflow that generates synthetic retail transactions, loads them into SQLite, and uses SQL aggregations, a CTE, and `LAG()` to calculate monthly revenue, gross profit, and month-over-month change.

## Run it

```bash
python projects/retail-sales-sql-analytics/generate_data.py
python projects/retail-sales-sql-analytics/run_analysis.py
```

The script creates `data/sales.csv` locally if it does not exist. The data is synthetic and generated with a fixed seed; it does not represent a real company or customers. `analysis.sql` also contains a ranked product revenue query.

## Verify

```bash
python -m unittest discover -s projects/retail-sales-sql-analytics -p "test_*.py"
```

## Analyst questions

- Which months generated the most revenue and gross profit?
- How did revenue change from the previous month?
- Which products rank highest by revenue?
- How would the results change if returns or discounts were added?
