import unittest
import numpy as np
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from P9 import load_data, task_computation, task_aggregations, task_computation_arrays, task_comparisons_masks, task_fancy_indexing, task_sorting_arrays

class TestNumPyStockDashboard(unittest.TestCase):
    def setUp(self):
        self.data = load_data()

    def test_data_shapes(self):
        self.assertIn("AAPL", self.data["unique_tickers"])
        self.assertEqual(len(self.data["unique_tickers"]), 6)
        self.assertEqual(self.data["prices"].shape[1], 4)

    def test_computation(self):
        res = task_computation(self.data)
        self.assertIn("Log Returns", res)
        self.assertIn("Simple Moving Average", res)

    def test_aggregations(self):
        res = task_aggregations(self.data)
        self.assertIn("Mean Close", res)
        self.assertIn("95% VaR", res)
        self.assertGreater(len(res), 50)

    def test_computation_arrays(self):
        res = task_computation_arrays(self.data)
        self.assertIn("Correlation Matrix", res)
        self.assertIn("Z-Score", res)

    def test_comparisons_masks(self):
        res = task_comparisons_masks(self.data)
        self.assertIn("Positive Return Sessions", res)
        self.assertIn("Volume Spike Sessions", res)

    def test_fancy_indexing(self):
        res = task_fancy_indexing(self.data)
        self.assertIn("Fancy Indexing", res)
        self.assertIn("AAPL Top 3 Volatility", res)

    def test_sorting_arrays(self):
        res = task_sorting_arrays(self.data)
        self.assertIn("Stock Ranking by Cumulative Performance", res)
        self.assertIn("Fast Partitioning", res)

if __name__ == "__main__":
    unittest.main()
