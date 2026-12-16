"""Streamlit demo; sample data works without external market-data access."""
from __future__ import annotations

import random
import pandas as pd
import streamlit as st

from indicators import calculate_indicators, classify_latest


def sample_prices() -> pd.Series:
    rng = random.Random(42)
    dates = pd.date_range(end=pd.Timestamp.today().normalize(), periods=180, freq="B")
    values = []
    value = 100.0
    for _ in dates:
        value *= 1 + rng.gauss(0.0004, 0.015)
        values.append(value)
    return pd.Series(values, index=dates, name="Close")


def live_prices(ticker: str) -> pd.Series:
    import yfinance as yf

    history = yf.Ticker(ticker).history(period="1y", auto_adjust=True)
    if history.empty or "Close" not in history:
        raise ValueError(f"No price history returned for {ticker!r}")
    return history["Close"].dropna()


st.set_page_config(page_title="AI Stock Decision Engine", layout="wide")
st.title("AI Stock Decision Engine")
st.caption("Educational indicator dashboard • Signals are descriptive rules, not predictions or investment advice.")

mode = st.sidebar.radio("Data source", ["Sample data", "Live Yahoo Finance data"])
prices = sample_prices()
if mode == "Live Yahoo Finance data":
    ticker = st.sidebar.text_input("Ticker", "AAPL").strip().upper()
    if st.sidebar.button("Load ticker"):
        try:
            prices = live_prices(ticker)
            st.session_state["prices"] = prices
            st.session_state["ticker"] = ticker
        except Exception as exc:  # External service failures should be visible to the user.
            st.error(f"Could not load live prices: {exc}")
    prices = st.session_state.get("prices", prices)
    st.caption(f"Showing {st.session_state.get('ticker', 'sample data until loaded')}")

rows = calculate_indicators(prices.to_list())
indicators = pd.DataFrame(rows, index=prices.index)
signal, strength = classify_latest(rows)
left, middle, right = st.columns(3)
left.metric("Rule-based signal", signal)
middle.metric("Indicator agreement", f"{strength}%")
right.metric("Latest close", f"{indicators['close'].iloc[-1]:.2f}")
st.line_chart(indicators[["close", "sma_20", "sma_50", "bb_upper", "bb_lower"]])
st.line_chart(indicators[["rsi_14"]])
st.dataframe(indicators.tail(10), use_container_width=True)
st.info("The signal combines RSI, MACD, and the 20-day average. It is a teaching example only and has not been validated as a trading strategy.")
