import math
import unittest

from indicators import calculate_indicators, classify_latest


class IndicatorTests(unittest.TestCase):
    def test_required_columns_and_finite_values(self):
        result = calculate_indicators(list(range(100, 160)))
        self.assertEqual(len(result), 60)
        self.assertTrue({"rsi_14", "macd", "sma_20", "bb_upper", "bb_lower"}.issubset(result[-1]))
        self.assertTrue(all(math.isfinite(value) for value in result[-1].values()))

    def test_flat_prices_have_neutral_rsi_and_hold_signal(self):
        result = calculate_indicators([100.0] * 60)
        self.assertEqual(result[-1]["rsi_14"], 50)
        self.assertEqual(classify_latest(result)[0], "HOLD")

    def test_invalid_prices_are_rejected(self):
        with self.assertRaises(ValueError):
            calculate_indicators([])


if __name__ == "__main__":
    unittest.main()
