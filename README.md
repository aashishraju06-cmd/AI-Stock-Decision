# Aashish Raju | Data Analytics Portfolio

Three runnable portfolio projects focused on Python, SQL, and financial analytics. Each project is published in its own public repository, with setup steps, sample or synthetic data, and a way to verify the core analysis.

| Project | What it demonstrates | Individual repository |
| --- | --- | --- |
| AI Stock Decision Engine | Market data, technical indicators, signals, and an interactive dashboard | [AI-Stock-Decision](https://github.com/aashishraju06-cmd/AI-Stock-Decision) |
| Retail Sales SQL Analytics | SQLite, joins, CTEs, window functions, and sales KPIs | [Retail-Sales-SQL-Analytics](https://github.com/aashishraju06-cmd/Retail-Sales-SQL-Analytics) |
| FinTech Credit Risk Analytics | Synthetic-data exploration and a transparent logistic-regression baseline | [FinTech-Credit-Risk-Analytics](https://github.com/aashishraju06-cmd/FinTech-Credit-Risk-Analytics) |

## Quick start

Open each repository above for standalone setup and run instructions. This repository also keeps the original project folders. The sample data is synthetic except when the stock app is explicitly switched to live Yahoo Finance data. No project makes investment or lending decisions; these are learning demonstrations.

## Verification

Run the project tests from this repository root:

```bash
python -m unittest discover -s stock_engine -p "test_*.py"
python -m unittest discover -s projects/retail-sales-sql-analytics -p "test_*.py"
python -m unittest discover -s projects/fintech-credit-risk -p "test_*.py"
```

Each standalone repository has its own GitHub Actions checks. A passing workflow means the included core calculations and data pipeline checks pass; live market data availability depends on Yahoo Finance and the network.

## Project status

- Stock engine: runnable with built-in sample data; optional live ticker lookup.
- Retail analytics: reproducible synthetic dataset and executable SQL analysis.
- Credit risk analytics: reproducible synthetic dataset and baseline model evaluation.

## Author

[Aashish Raju on GitHub](https://github.com/aashishraju06-cmd)
