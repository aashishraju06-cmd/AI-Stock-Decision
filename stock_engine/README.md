# AI Stock Decision Engine

An interactive, explainable dashboard that calculates RSI, MACD, moving averages, and Bollinger Bands and summarizes those indicators with a simple BUY / HOLD / SELL rule.

## Run it

```bash
python -m venv .venv
# Activate the environment, then:
pip install -r stock_engine/requirements.txt
streamlit run stock_engine/app.py
```

The default **Sample data** mode works without a market-data service. Choose **Live Yahoo Finance data** and enter a ticker to request the latest year of prices. Live results depend on network access and Yahoo Finance availability.

## Check the calculations

```bash
python -m unittest discover -s stock_engine -p "test_*.py"
```

## How the rule works

The displayed label combines RSI thresholds, MACD versus its signal line, and the latest close versus its 20-day average. The percentage is indicator agreement strength; it is not a probability of profit, model confidence, or backtest result. The dashboard is for educational use only and is not investment advice.
