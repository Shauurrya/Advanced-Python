import unittest
import json
import os
import sys

from stock_dashboard import app

class TestStockDashboard(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_get_all_stocks(self):
        response = self.app.get('/api/stocks')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)
        self.assertGreater(len(data), 0)
        self.assertEqual(data[0]['symbol'], 'AAPL')

    def test_get_stocks_filtered_by_sector(self):
        response = self.app.get('/api/stocks?sector=Technology')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        for stock in data:
            self.assertEqual(stock['sector'].lower(), 'technology')

    def test_get_stock_by_symbol(self):
        response = self.app.get('/api/stocks/AAPL')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['name'], 'Apple Inc.')
        self.assertIn('history', data)

    def test_get_stock_not_found(self):
        response = self.app.get('/api/stocks/NONEXISTENT')
        self.assertEqual(response.status_code, 404)
        data = json.loads(response.data)
        self.assertIn('error', data)

    def test_get_stock_history(self):
        response = self.app.get('/api/stocks/AAPL/history')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['symbol'], 'AAPL')
        self.assertIsInstance(data['history'], list)
        self.assertGreater(len(data['history']), 0)

    def test_post_stock(self):
        new_stock = {
            "symbol": "NVDA",
            "name": "NVIDIA Corp.",
            "price": 875.12,
            "change": 4.50,
            "sector": "Technology"
        }
        response = self.app.post('/api/stocks', 
                                 data=json.dumps(new_stock), 
                                 content_type='application/json')
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['symbol'], 'NVDA')
        self.assertEqual(data['history'], [875.12])

        # Verify it was added
        response = self.app.get('/api/stocks/NVDA')
        self.assertEqual(response.status_code, 200)

    def test_post_stock_missing_fields(self):
        incomplete_stock = {
            "symbol": "AMD",
            "name": "Advanced Micro Devices"
        }
        response = self.app.post('/api/stocks', 
                                 data=json.dumps(incomplete_stock), 
                                 content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_put_stock(self):
        update_data = {
            "price": 180.00,
            "change": 2.50
        }
        response = self.app.put('/api/stocks/AAPL', 
                                data=json.dumps(update_data), 
                                content_type='application/json')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['price'], 180.00)
        self.assertEqual(data['change'], 2.50)
        # Check that history includes the new price
        self.assertEqual(data['history'][-1], 180.00)

    def test_delete_stock(self):
        # First ensure TSLA is there
        response = self.app.get('/api/stocks/TSLA')
        self.assertEqual(response.status_code, 200)

        # Delete it
        response = self.app.delete('/api/stocks/TSLA')
        self.assertEqual(response.status_code, 200)

        # Verify it's gone
        response = self.app.get('/api/stocks/TSLA')
        self.assertEqual(response.status_code, 404)

    def test_get_dashboard_stats(self):
        from stock_dashboard import stocks as current_stocks
        response = self.app.get('/api/stocks/stats')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertIn('average_price', data)
        self.assertIn('top_gainer', data)
        self.assertIn('top_loser', data)
        self.assertIn('sector_distribution', data)
        self.assertIn('total_stocks', data)
        self.assertEqual(data['total_stocks'], len(current_stocks))
        self.assertIsInstance(data['average_price'], float)

    def test_simulate_market(self):
        # Get price before simulation
        response = self.app.get('/api/stocks/AAPL')
        aapl_before = json.loads(response.data)
        old_price = aapl_before['price']

        # Trigger simulation
        response = self.app.post('/api/stocks/simulate')
        self.assertEqual(response.status_code, 200)
        sim_data = json.loads(response.data)
        self.assertIn('message', sim_data)

        # Get price after simulation
        response = self.app.get('/api/stocks/AAPL')
        aapl_after = json.loads(response.data)
        new_price = aapl_after['price']
        
        # Verify history grew
        self.assertGreater(len(aapl_after['history']), len(aapl_before['history']))

if __name__ == '__main__':
    unittest.main()
