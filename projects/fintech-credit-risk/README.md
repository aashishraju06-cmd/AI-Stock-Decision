# FinTech Credit Risk Analytics

An educational classification workflow with deterministic synthetic borrower records, a small logistic-regression baseline, and a Streamlit dashboard for basic model metrics.

## Run it

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r projects/fintech-credit-risk/requirements.txt
python projects/fintech-credit-risk/generate_data.py
python projects/fintech-credit-risk/model.py
streamlit run projects/fintech-credit-risk/app.py
```

The model uses a reproducible random 80/20 split and reports accuracy, precision, and recall. Metrics are computed from generated data and should not be presented as production performance.

## Verify

```bash
python -m unittest discover -s projects/fintech-credit-risk -p "test_*.py"
```

## Responsible use

All rows are synthetic. This project is not a lending tool and has not been validated for fairness, calibration, regulatory compliance, or use on real applicants. A production credit model requires suitable representative data, domain review, governance, and monitoring.
