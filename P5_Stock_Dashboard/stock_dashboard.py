from flask import Flask, jsonify, request, abort
import random

# App
app = Flask(__name__)

# Data
stocks = [
    {"symbol": "AAPL", "name": "Apple Inc.", "price": 175.50, "change": 1.25, "sector": "Technology", "history": [173.00, 174.20, 175.50]},
    {"symbol": "MSFT", "name": "Microsoft Corp.", "price": 420.10, "change": -0.85, "sector": "Technology", "history": [422.00, 421.50, 420.10]},
    {"symbol": "GOOGL", "name": "Alphabet Inc.", "price": 150.30, "change": 2.10, "sector": "Technology", "history": [147.50, 149.00, 150.30]},
    {"symbol": "AMZN", "name": "Amazon.com Inc.", "price": 178.20, "change": -1.15, "sector": "Consumer Cyclical", "history": [180.00, 179.50, 178.20]},
    {"symbol": "TSLA", "name": "Tesla Inc.", "price": 170.60, "change": -3.40, "sector": "Consumer Cyclical", "history": [176.00, 174.00, 170.60]},
    {"symbol": "INTC", "name": "Intel Corp.", "price": 43.20, "change": 0.50, "sector": "Technology", "history": [42.50, 42.80, 43.20]},
    {"symbol": "META", "name": "Meta Platforms Inc.", "price": 505.20, "change": 1.80, "sector": "Technology", "history": [498.00, 500.00, 505.20]},
    {"symbol": "NFLX", "name": "Netflix Inc.", "price": 610.50, "change": -2.30, "sector": "Communication Services", "history": [615.00, 612.00, 610.50]},
    {"symbol": "JPM", "name": "JPMorgan Chase & Co.", "price": 195.40, "change": 0.75, "sector": "Financial Services", "history": [194.00, 194.50, 195.40]},
    {"symbol": "V", "name": "Visa Inc.", "price": 275.80, "change": -0.45, "sector": "Financial Services", "history": [277.00, 276.50, 275.80]}
]

# Routes
@app.route('/api/stocks', methods=['GET'])
def get_stocks():
    # Filter
    sector_filter = request.args.get('sector')
    if sector_filter:
        return jsonify([s for s in stocks if s['sector'].lower() == sector_filter.lower()])
    # Return
    return jsonify(stocks)

@app.route('/api/stocks/stats', methods=['GET'])
def get_dashboard_stats():
    # Stats
    if not stocks:
        return jsonify({"average_price": 0.0, "top_gainer": None, "top_loser": None, "sector_distribution": {}, "total_stocks": 0})
    avg_price = round(sum(s['price'] for s in stocks) / len(stocks), 2)
    gainer = max(stocks, key=lambda s: s['change'])
    loser = min(stocks, key=lambda s: s['change'])
    sector_dist = {}
    for s in stocks:
        sector_dist[s['sector']] = sector_dist.get(s['sector'], 0) + 1
    # Return
    return jsonify({
        "average_price": avg_price,
        "top_gainer": {"symbol": gainer['symbol'], "name": gainer['name'], "change": gainer['change']},
        "top_loser": {"symbol": loser['symbol'], "name": loser['name'], "change": loser['change']},
        "sector_distribution": sector_dist,
        "total_stocks": len(stocks)
    })

@app.route('/api/stocks/<symbol>', methods=['GET'])
def get_stock(symbol):
    # Search
    stock = next((s for s in stocks if s['symbol'].upper() == symbol.upper()), None)
    if not stock:
        # Error
        abort(404, description="Stock not found")
    # Return
    return jsonify(stock)

@app.route('/api/stocks/<symbol>/history', methods=['GET'])
def get_stock_history(symbol):
    # Search
    stock = next((s for s in stocks if s['symbol'].upper() == symbol.upper()), None)
    if not stock:
        # Error
        abort(404, description="Stock not found")
    # Return
    return jsonify({"symbol": stock['symbol'], "history": stock.get('history', [stock['price']])})

@app.route('/api/stocks', methods=['POST'])
def add_stock():
    # Validate
    if not request.json:
        abort(400, description="Request body must be JSON")
    required = ['symbol', 'name', 'price', 'change', 'sector']
    for field in required:
        if field not in request.json:
            abort(400, description=f"Missing required field: {field}")
    symbol = request.json['symbol'].upper()
    if any(s['symbol'] == symbol for s in stocks):
        abort(400, description="Stock already exists")
    # Add
    price = float(request.json['price'])
    new_stock = {
        "symbol": symbol,
        "name": request.json['name'],
        "price": price,
        "change": float(request.json['change']),
        "sector": request.json['sector'],
        "history": [price]
    }
    stocks.append(new_stock)
    # Return
    return jsonify(new_stock), 201

@app.route('/api/stocks/<symbol>', methods=['PUT'])
def update_stock(symbol):
    # Search
    stock = next((s for s in stocks if s['symbol'].upper() == symbol.upper()), None)
    if not stock:
        # Error
        abort(404, description="Stock not found")
    if not request.json:
        abort(400, description="Request body must be JSON")
    # Update
    if 'name' in request.json:
        stock['name'] = request.json['name']
    if 'price' in request.json:
        price = float(request.json['price'])
        stock['price'] = price
        stock.setdefault('history', []).append(price)
    if 'change' in request.json:
        stock['change'] = float(request.json['change'])
    if 'sector' in request.json:
        stock['sector'] = request.json['sector']
    # Return
    return jsonify(stock)

@app.route('/api/stocks/<symbol>', methods=['DELETE'])
def delete_stock(symbol):
    # Search
    global stocks
    stock = next((s for s in stocks if s['symbol'].upper() == symbol.upper()), None)
    if not stock:
        # Error
        abort(404, description="Stock not found")
    # Delete
    stocks = [s for s in stocks if s['symbol'].upper() != symbol.upper()]
    # Return
    return jsonify({"message": f"Stock {symbol.upper()} deleted successfully"}), 200

@app.route('/api/stocks/simulate', methods=['POST'])
def simulate_market():
    # Simulate
    for stock in stocks:
        change_pct = random.uniform(-0.03, 0.03)
        old_price = stock['price']
        new_price = round(old_price * (1.0 + change_pct), 2)
        stock['price'] = new_price
        stock['change'] = round(new_price - old_price, 2)
        stock.setdefault('history', []).append(new_price)
        if len(stock['history']) > 10:
            stock['history'].pop(0)
    # Return
    return jsonify({"message": "Market simulation complete", "stocks": stocks}), 200

# Handlers
@app.errorhandler(404)
def not_found(e):
    # JSON
    return jsonify({"error": e.description}), 404

@app.errorhandler(400)
def bad_request(e):
    # JSON
    return jsonify({"error": e.description}), 400

# Main
if __name__ == '__main__':
    # Run
    app.run(port=5000, debug=True)
