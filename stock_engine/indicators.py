"""Technical indicators implemented with the Python standard library."""
from __future__ import annotations

import math
from collections.abc import Sequence


def _average(values: Sequence[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def _ema(values: Sequence[float], span: int) -> list[float]:
    alpha = 2 / (span + 1)
    output = []
    current = float(values[0])
    for value in values:
        current = alpha * float(value) + (1 - alpha) * current
        output.append(current)
    return output


def calculate_indicators(prices: Sequence[float]) -> list[dict[str, float]]:
    """Return close, moving averages, MACD, RSI, and Bollinger Bands."""
    close = [float(value) for value in prices if value is not None and math.isfinite(float(value))]
    if not close:
        raise ValueError("At least one valid closing price is required")
    ema12, ema26 = _ema(close, 12), _ema(close, 26)
    macd = [a - b for a, b in zip(ema12, ema26)]
    macd_signal = _ema(macd, 9)
    changes = [0.0] + [close[i] - close[i - 1] for i in range(1, len(close))]
    gains = [max(change, 0.0) for change in changes]
    losses = [max(-change, 0.0) for change in changes]
    rows = []
    for index, value in enumerate(close):
        start20 = max(0, index - 19)
        start50 = max(0, index - 49)
        mean20 = _average(close[start20:index + 1])
        window20 = close[start20:index + 1]
        std20 = math.sqrt(_average([(x - mean20) ** 2 for x in window20]))
        start14 = max(1, index - 13)
        gain_window = gains[start14:index + 1]
        loss_window = losses[start14:index + 1]
        avg_gain, avg_loss = _average(gain_window), _average(loss_window)
        if avg_loss == 0 and avg_gain == 0:
            rsi = 50.0
        elif avg_loss == 0:
            rsi = 100.0
        elif avg_gain == 0:
            rsi = 0.0
        else:
            rsi = 100 - (100 / (1 + avg_gain / avg_loss))
        rows.append({
            "close": value,
            "sma_20": mean20,
            "sma_50": _average(close[start50:index + 1]),
            "macd": macd[index],
            "macd_signal": macd_signal[index],
            "rsi_14": rsi,
            "bb_upper": mean20 + 2 * std20,
            "bb_lower": mean20 - 2 * std20,
        })
    return rows


def classify_latest(indicators: Sequence[dict[str, float]]) -> tuple[str, int]:
    """Create a simple, explainable indicator summary (not a forecast)."""
    if not indicators:
        raise ValueError("Indicator results cannot be empty")
    latest = indicators[-1]
    score = 0
    score += 1 if latest["rsi_14"] < 35 else -1 if latest["rsi_14"] > 65 else 0
    macd_gap = latest["macd"] - latest["macd_signal"]
    price_gap = latest["close"] - latest["sma_20"]
    score += 1 if macd_gap > 1e-9 else -1 if macd_gap < -1e-9 else 0
    score += 1 if price_gap > 1e-9 else -1 if price_gap < -1e-9 else 0
    label = "BUY" if score >= 2 else "SELL" if score <= -2 else "HOLD"
    strength = round(50 + abs(score) * (50 / 3))
    return label, min(strength, 100)
