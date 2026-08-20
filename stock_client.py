import requests
import sys

# Encoding
sys.stdout.reconfigure(encoding='utf-8')

# URL
base_url = "http://127.0.0.1:5000/api/stocks"


def separator(title=""):
    # Divider
    line = "=" * 70
    if title:
        print(line)
        print(f"  {title}")
    print(line)


def print_stock_table(data):
    # Header
    print(f"  {'Symbol':<8} {'Company':<28} {'Price':>10} {'Change':>9} {'Sector'}")
    print("  " + "-" * 66)
    for s in data:
        # Row
        change = s['change']
        sign = "+" if change >= 0 else ""
        print(f"  {s['symbol']:<8} {s['name']:<28} ${s['price']:>9.2f} {sign}{change:>+7.2f}%  {s['sector']}")
    print()


def run_demo():
    # Start
    separator("STOCK MARKET DASHBOARD - CLIENT DEMO")
    print()

    # GET-All
    print("[GET] Retrieve All Stocks")
    separator()
    try:
        r = requests.get(base_url, timeout=3)
        print(f"  Status Code : {r.status_code} OK")
        print()
        print_stock_table(r.json())
    except Exception as e:
        print(f"  Connection failed. Start the server first: {e}")
        return

    # GET-One
    print("[GET] Retrieve Single Stock (AAPL)")
    separator()
    r = requests.get(f"{base_url}/AAPL", timeout=3)
    print(f"  Status Code : {r.status_code}")
    data = r.json()
    print(f"  Symbol      : {data['symbol']}")
    print(f"  Name        : {data['name']}")
    print(f"  Price       : ${data['price']:.2f}")
    print(f"  Change      : {data['change']:+.2f}%")
    print(f"  Sector      : {data['sector']}")
    print(f"  History     : {data.get('history', [])}")
    print()

    # POST
    print("[POST] Add New Stock (AMD)")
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

    # PUT
    print("[PUT] Update Existing Stock (AAPL)")
    separator()
    update_data = {"price": 182.50, "change": 1.75}
    r = requests.put(f"{base_url}/AAPL", json=update_data, timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    print(f"  Updated     : {r.json()}")
    print()

    # DELETE
    print("[DELETE] Remove Stock (TSLA)")
    separator()
    r = requests.delete(f"{base_url}/TSLA", timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    print(f"  Response    : {r.json()}")
    print()

    # Updated List
    print("[GET] Updated Stock List After Changes")
    separator()
    r = requests.get(base_url, timeout=3)
    print(f"  Status Code : {r.status_code} OK")
    print()
    print_stock_table(r.json())

    # Error 404
    print("[ERROR] 404 - Requesting Non-Existent Stock (XYZ)")
    separator()
    r = requests.get(f"{base_url}/XYZ", timeout=3)
    print(f"  Status Code : {r.status_code} Not Found")
    print(f"  Response    : {r.json()}")
    print()

    # Error 400
    print("[ERROR] 400 - POST With Missing Required Fields")
    separator()
    r = requests.post(base_url, json={"name": "No Symbol Inc."}, timeout=3)
    print(f"  Status Code : {r.status_code} Bad Request")
    print(f"  Response    : {r.json()}")
    print()

    # Connection Error
    print("[ERROR] Connection Failure - Server On Wrong Port (9999)")
    separator()
    try:
        requests.get("http://127.0.0.1:9999/api/stocks", timeout=2)
    except requests.exceptions.ConnectionError as e:
        print(f"  Caught : {type(e).__name__} - Target machine actively refused connection")
    print()

    # Invalid URL
    print("[ERROR] Invalid Domain / Unreachable URL")
    separator()
    try:
        requests.get("http://this-domain-does-not-exist-xyz.com/api/stocks", timeout=2)
    except requests.exceptions.RequestException as e:
        print(f"  Caught : {type(e).__name__} - Name or service not known")
    print()

    # Done
    separator("DEMO COMPLETE")
    print()


# Main
if __name__ == '__main__':
    # Run
    run_demo()
