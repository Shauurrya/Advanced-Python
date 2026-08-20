import requests
import sys

# Encoding for clean terminal output
sys.stdout.reconfigure(encoding='utf-8')

# API Base URL
base_url = "http://127.0.0.1:5000/api/stocks"


def separator(title=""):
    line = "=" * 70
    if title:
        print(line)
        print(f"  {title}")
    print(line)


def print_stock_table(data):
    print(f"  {'Symbol':<8} {'Company':<28} {'Price':>10} {'Change':>9} {'Sector'}")
    print("  " + "-" * 66)
    for s in data:
        change = s['change']
        sign = "+" if change >= 0 else ""
        print(f"  {s['symbol']:<8} {s['name']:<28} ${s['price']:>9.2f} {sign}{change:>+7.2f}%  {s['sector']}")
    print()


def run_demo():
    separator("STOCK MARKET DASHBOARD - CLIENT DEMO")
    print()

    # 1. GET - Retrieve All Stocks
    print("[GET] 1. Retrieve All Stocks from API")
    separator()
    try:
        r = requests.get(base_url, timeout=3)
        print(f"  Status Code : {r.status_code} OK")
        print()
        print_stock_table(r.json())
    except Exception as e:
        print(f"  Connection failed. Please ensure the server is running on port 5000: {e}")
        return

    # 2. GET - Retrieve Single Stock
    print("[GET] 2. Retrieve Single Stock (AAPL)")
    separator()
    r = requests.get(f"{base_url}/AAPL", timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    data = r.json()
    print(f"  Symbol      : {data['symbol']}")
    print(f"  Name        : {data['name']}")
    print(f"  Price       : ${data['price']:.2f}")
    print(f"  Change      : {data['change']:+.2f}%")
    print(f"  Sector      : {data['sector']}")
    print(f"  History     : {data.get('history', [])}")
    print()

    # 3. POST - Add New Stock
    print("[POST] 3. Add New Stock (AMD)")
    separator()
    new_stock = {
        "symbol": "AMD",
        "name": "Advanced Micro Devices Inc.",
        "price": 170.20,
        "change": 3.15,
        "sector": "Technology"
    }
    r = requests.post(base_url, json=new_stock, timeout=3)
    print(f"  Status Code : {r.status_code} Created")
    print(f"  Added       : {r.json()}")
    print()

    # 4. PUT - Update Existing Stock
    print("[PUT] 4. Update Existing Stock (AAPL Price & Change)")
    separator()
    update_data = {"price": 182.50, "change": 1.75}
    r = requests.put(f"{base_url}/AAPL", json=update_data, timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    print(f"  Updated     : {r.json()}")
    print()

    # 5. DELETE - Remove a Stock
    print("[DELETE] 5. Remove Stock (TSLA)")
    separator()
    r = requests.delete(f"{base_url}/TSLA", timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    print(f"  Response    : {r.json()}")
    print()

    # 6. GET - Updated Stock List
    print("[GET] 6. Updated Stock List After Changes")
    separator()
    r = requests.get(base_url, timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    print()
    print_stock_table(r.json())

    # 7. Error Handling: 404 Not Found
    print("[ERROR HANDLING] 7. 404 - Requesting Non-Existent Stock (XYZ)")
    separator()
    r = requests.get(f"{base_url}/XYZ", timeout=3)
    print(f"  Status Code : {r.status_code} Not Found")
    print(f"  Response    : {r.json()}")
    print()

    # 8. Error Handling: 400 Bad Request
    print("[ERROR HANDLING] 8. 400 - POST With Missing Required Fields")
    separator()
    r = requests.post(base_url, json={"name": "No Symbol Inc."}, timeout=3)
    print(f"  Status Code : {r.status_code} Bad Request")
    print(f"  Response    : {r.json()}")
    print()

    # 9. Error Handling: Connection Failure (Wrong Port)
    print("[ERROR HANDLING] 9. Connection Failure - Server On Wrong Port (9999)")
    separator()
    try:
        requests.get("http://127.0.0.1:9999/api/stocks", timeout=2)
    except requests.exceptions.ConnectionError as e:
        print(f"  Caught Exception : {type(e).__name__} (Connection refused as expected)")
    print()

    # 10. Error Handling: Invalid / Unreachable Domain
    print("[ERROR HANDLING] 10. Invalid Domain / Unreachable URL")
    separator()
    try:
        requests.get("http://this-domain-does-not-exist-xyz.com/api/stocks", timeout=2)
    except requests.exceptions.RequestException as e:
        print(f"  Caught Exception : {type(e).__name__} (Host resolution/Network failed as expected)")
    print()

    separator("DEMO COMPLETE")
    print()


if __name__ == '__main__':
    run_demo()
