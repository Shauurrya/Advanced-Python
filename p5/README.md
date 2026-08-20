# Lab P5: Domain Based Data Exchange Using JSON, HTTP Methods, Status Codes & Error Handling

## Domain: Stock Market Dashboard

This project demonstrates RESTful Web API development using Python (Flask), JSON data exchange, HTTP methods (GET, POST, PUT, DELETE), status codes, and client-side error handling using `requests`.

---

## Files in this Folder

| File | Description |
| :--- | :--- |
| **`stock_dashboard.py`** | Flask Web API server providing JSON stock market data and endpoints. |
| **`stock_client.py`** | Python client using `requests` library to perform CRUD operations and demonstrate error handling. |
| **`test_stock_dashboard.py`** | Unit test suite containing 11 test cases validating endpoints, status codes, and edge cases. |
| **`run.bat`** | Windows batch script to launch the server, execute client demo, or run tests with a single click. |

---

## API Endpoints

| Method | Endpoint | Description | Expected Status |
| :--- | :--- | :--- | :--- |
| **GET** | `/api/stocks` | Retrieve all 10 stock records (supports `?sector=...`) | `200 OK` |
| **GET** | `/api/stocks/<symbol>` | Retrieve single stock details | `200 OK` / `404 Not Found` |
| **GET** | `/api/stocks/stats` | Retrieve market summary statistics | `200 OK` |
| **POST** | `/api/stocks` | Add a new stock to the dataset | `201 Created` / `400 Bad Request` |
| **PUT** | `/api/stocks/<symbol>` | Update existing stock price & information | `200 OK` / `404 Not Found` |
| **DELETE** | `/api/stocks/<symbol>` | Remove a stock from the dataset | `200 OK` / `404 Not Found` |
| **POST** | `/api/stocks/simulate` | Simulate price updates across all stocks | `200 OK` |

---

## How to Run

### Method 1: Using the Batch Runner
Double-click `run.bat` or run:
```cmd
cd p5
run.bat
```

### Method 2: Manual Terminal Execution
1. **Start the API Server**:
   ```cmd
   python stock_dashboard.py
   ```
2. **In a separate terminal, run the Client Demo**:
   ```cmd
   python stock_client.py
   ```
3. **Run Automated Tests**:
   ```cmd
   python -m unittest test_stock_dashboard.py
   ```
