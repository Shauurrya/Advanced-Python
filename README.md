# Advanced Python - Stock Market Exchange Domain

**Student:** Shaurya Garg
**Domain:** Stock Market Exchange
**University:** Christ University

A collection of **9 compiled Python programs** covering advanced Python topics, all implemented around the **Stock Market Exchange** domain.

---

## Repository Structure

```
Advanced Python/
├── P1.py                               # OOP: Abstract classes, Inheritance, Polymorphism
├── P2.py                               # Regex-based Login & Registration System
├── P3.py                               # PyQt6 GUI - Stock Portfolio Manager
├── P4.py                               # Live API Data Fetch - Yahoo Finance Dashboard
├── p5/
│   ├── stock_dashboard.py              # P5 Flask REST API Server
│   └── stock_client.py                 # P5 Python Requests Client
├── deploy.py                           # P6 Streamlit Widget Demo App
├── stocks.txt                          # P7 Data file (Stock Records)
├── P8/
│   ├── P8.py                           # Pandas Lab - Web Server Log Analysis
│   └── web_server_log_100_records.csv  # Dataset for P8
└── P9/
    ├── P9.py                           # NumPy Stock Market Analysis + Tkinter GUI
    └── stock_market_data.csv           # Dataset for P9
```

---

## Programs Overview

### P1 - Object-Oriented Programming Concepts
**File:** [P1.py](P1.py)

Demonstrates OOP in the **Stock Market** domain:
- **Abstract Base Class:** `Asset` with abstract method `calculate_value()`
- **Derived Classes:** `Stock` (price x shares), `Option` (price x contracts x 100)
- **Polymorphism:** Mixed asset list invoking same method with different results
- **Bonus Classwork:** `Shape` abstract class with `Circle`, `Rectangle`, `Square`, `Triangle`

```bash
python P1.py
```

---

### P2 - Regex-Based Login & Registration System
**File:** [P2.py](P2.py)

Stock Market Dashboard login/registration with full input validation using all major `re` module functions:

| re function | Usage |
|---|---|
| `re.match()` | Username starts with a letter |
| `re.fullmatch()` | Username alphanumeric 5-12 chars |
| `re.compile()` | Pre-compiled email pattern |
| `re.split()` | Extract email domain |
| `re.findall()` | Verify phone digit count |
| `re.search()` | Password digit & special char check |
| `re.sub()` | Mask password for display |

```bash
python P2.py
```

---

### P3 - PyQt6 GUI Application
**File:** [P3.py](P3.py)

A **Stock Portfolio Manager** GUI built with PyQt6:
- **4 Layout Managers:** `QVBoxLayout`, `QHBoxLayout`, `QGridLayout`, `QFormLayout`
- **5+ Widgets:** `QLineEdit`, `QComboBox`, `QDoubleSpinBox`, `QSpinBox`, `QCheckBox`, `QTableWidget`, `QPushButton`
- **5 Signal-Slot Connections:** Submit, Clear, Exit, Type change, Search filter
- **3 Event Handlers:** `closeEvent`, `keyPressEvent`, `mousePressEvent`

```bash
pip install PyQt6
python P3.py
```

---

### P4 - Live API Data Fetch (Yahoo Finance)
**File:** [P4.py](P4.py)

A **real-time Stock Market Dashboard** fetching live data from Yahoo Finance API:
- Fetches OHLCV data, day-high, day-low, volume, previous close
- Custom `QPainter` price chart with gradient fill
- Demonstrates all major dict functions: `get()`, `update()`, `keys()`, `items()`, dict comprehension
- Multi-threaded using `QThread`

```bash
pip install PyQt6
python P4.py
```

---

### P5 - Domain-Based Data Exchange (Flask REST API)
**Server:** [p5/stock_dashboard.py](p5/stock_dashboard.py) | **Client:** [p5/stock_client.py](p5/stock_client.py)

A **Flask REST API** for the Stock Market domain:

| HTTP Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/stocks` | Retrieve all stocks |
| `GET` | `/api/stocks/<symbol>` | Retrieve one stock |
| `POST` | `/api/stocks` | Add a new stock |
| `PUT` | `/api/stocks/<symbol>` | Update a stock |
| `DELETE` | `/api/stocks/<symbol>` | Remove a stock |
| `POST` | `/api/stocks/simulate` | Simulate market movement |

```bash
# Terminal 1 - Start server
pip install flask requests
cd p5
python stock_dashboard.py

# Terminal 2 - Run client demo
cd p5
python stock_client.py
```

---

### P6 - Streamlit Application
**File:** [deploy.py](deploy.py)

An interactive **Streamlit Widget Presentation & Demo** app:
- `st.text_input`, `st.slider`, `st.selectbox`, `st.file_uploader`, `st.dataframe`, `st.line_chart`

```bash
pip install streamlit pandas numpy
streamlit run deploy.py
```

---

### P7 - Domain-Based File Management Application
**Data File:** [stocks.txt](stocks.txt)

A **Stock Portfolio File Management** system using text files with pipe-delimited records:

```
STK001|owner|SYMBOL|price|qty|date|email
```

Fields: Stock ID, Owner, Ticker Symbol, Price, Quantity, Purchase Date, Email
Validated with Regular Expressions (Stock ID format, email, date).

---

### P8 - Pandas Lab: Web Server Log Analysis
**Files:** [P8/P8.py](P8/P8.py) | [P8/web_server_log_100_records.csv](P8/web_server_log_100_records.csv)

Complete **Pandas Lab Exercise** on a 100-record web server log dataset:
- **Part A:** Load dataset, display first/last 10 records
- **Part B:** shape, dtypes, info(), describe(), sample(), missing values, unique values
- **Part C:** 20 indexing questions using `[]`, `.loc[]`, `.iloc[]`

```bash
pip install pandas
cd P8
python P8.py
```

---

### P9 - NumPy Stock Market Analysis
**Files:** [P9/P9.py](P9/P9.py) | [P9/stock_market_data.csv](P9/stock_market_data.csv)

A **Tkinter GUI + NumPy** application for stock market analysis (6 stock tickers):

| Task | Topic |
|---|---|
| 1 | Computation with NumPy (log returns, SMA, cumulative returns) |
| 2 | Aggregations (mean, std, min, max, median, VaR, volume) |
| 3 | Array Broadcasting & Correlation Matrix |
| 4 | Comparisons, Masks & Boolean Arrays |
| 5 | Fancy Indexing |
| 6 | Sorting Arrays (stock rankings) |
| 7 | Visualization (Line, Bar, Histogram, Scatter, Box plots) |

```bash
# GUI mode
pip install numpy matplotlib
cd P9
python P9.py

# CLI mode
python P9.py --cli
```

---

## Requirements

Install all dependencies:

```bash
pip install PyQt6 flask requests streamlit pandas numpy matplotlib pypdf
```

---

## Notes

- P3 and P4 require a display (not suitable for headless servers)
- P5 requires the Flask server to be running before executing the client
- P4 requires an internet connection to fetch live Yahoo Finance data
- P9 dataset contains 6 stock tickers: AAPL, MSFT, TSLA, NVDA, AMZN, GOOGL

---

*All programs are written in Python 3.10+ and tested on Windows.*
