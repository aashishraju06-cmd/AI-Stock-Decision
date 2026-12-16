# Aashish Raju | Data Analytics Portfolio

Three runnable portfolio projects focused on Python, SQL, and financial analytics. Each project includes its own setup steps, sample or synthetic data, and a way to verify the core analysis.

| Project | What it demonstrates | Start here |
| --- | --- | --- |
| AI Stock Decision Engine | Market data, technical indicators, signals, and an interactive dashboard | [`stock_engine/README.md`](stock_engine/README.md) |
| Retail Sales SQL Analytics | SQLite, joins, CTEs, window functions, and sales KPIs | [`projects/retail-sales-sql-analytics/README.md`](projects/retail-sales-sql-analytics/README.md) |
| FinTech Credit Risk Analytics | Synthetic-data exploration and a transparent logistic-regression baseline | [`projects/fintech-credit-risk/README.md`](projects/fintech-credit-risk/README.md) |

## Quick start

Each folder has separate dependencies and instructions. The sample data is synthetic except when the stock app is explicitly switched to live Yahoo Finance data. No project makes investment or lending decisions; these are learning demonstrations.

## Verification

Run the project tests from the repository root:

```bash
python -m unittest discover -s stock_engine -p "test_*.py"
python -m unittest discover -s projects/retail-sales-sql-analytics -p "test_*.py"
python -m unittest discover -s projects/fintech-credit-risk -p "test_*.py"
```

GitHub Actions runs these checks on pushes and pull requests. A passing workflow means the included core calculations and data pipeline checks pass; live market data availability depends on Yahoo Finance and the network.

## Project status

- Stock engine: runnable with built-in sample data; optional live ticker lookup.
- Retail analytics: reproducible synthetic dataset and executable SQL analysis.
- Credit risk analytics: reproducible synthetic dataset and baseline model evaluation.

## Author

[Aashish Raju on GitHub](https://github.com/aashishraju06-cmd)
