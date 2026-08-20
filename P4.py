import sys
import json
import ssl
import urllib.request
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QTextEdit, QFrame, QSizePolicy, QHeaderView
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QPointF, QTimer
from PyQt6.QtGui import QPainter, QPen, QColor, QBrush, QLinearGradient, QPainterPath, QFont


# Worker
class ApiWorker(QThread):
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, symbol):
        super().__init__()
        self.symbol = symbol

    def run(self):
        try:
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{self.symbol}?range=1d&interval=5m"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            ctx = ssl._create_unverified_context()
            with urllib.request.urlopen(req, context=ctx, timeout=10) as res:
                raw = json.loads(res.read().decode())
            # Unpack
            chart_data = raw.get("chart", {})
            result = chart_data.get("result", [])
            if not result:
                self.error.emit("No trade data found for this symbol.")
                return
            node = result[0]
            meta = node.get("meta", {})
            quote = node.get("indicators", {}).get("quote", [{}])[0]
            timestamps = node.get("timestamp", [])
            closes = quote.get("close", [])
            # Comprehension
            history = {int(t): float(p) for t, p in zip(timestamps, closes) if t and p}
            processed = {
                "symbol": meta.get("symbol", self.symbol).upper(),
                "name": meta.get("longName", meta.get("shortName", self.symbol.upper())),
                "price": meta.get("regularMarketPrice") or 0.0,
                "prev_close": meta.get("previousClose") or 0.0,
                "high": meta.get("regularMarketDayHigh") or 0.0,
                "low": meta.get("regularMarketDayLow") or 0.0,
                "volume": meta.get("regularMarketVolume") or 0,
                "currency": meta.get("currency", "USD"),
                "history": history,
                "keys": list(meta.keys()),
            }
            self.finished.emit(processed)
        except Exception as e:
            self.error.emit(str(e))


# Chart
class LineChart(QWidget):
    def __init__(self):
        super().__init__()
        self.prices = []
        self.is_up = True
        self.setMinimumHeight(180)

    def set_data(self, prices, is_up):
        self.prices = [p for p in prices if p]
        self.is_up = is_up
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.fillRect(self.rect(), QColor("#0D0D1A"))

        # Border
        p.setPen(QPen(QColor("#2A2A40"), 1))
        p.drawRoundedRect(self.rect().adjusted(0, 0, -1, -1), 6, 6)

        if len(self.prices) < 2:
            p.setPen(QColor("#505070"))
            p.setFont(QFont("Segoe UI", 10))
            p.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "No chart data — search a stock to load")
            return

        w, h = self.width(), self.height()
        pad = 30
        mn, mx = min(self.prices), max(self.prices)
        span = (mx - mn) if mx != mn else 1.0
        n = len(self.prices)

        # Points
        pts = []
        for i, val in enumerate(self.prices):
            x = pad + (w - pad * 2) * (i / (n - 1))
            y = (h - pad) - (h - pad * 2) * ((val - mn) / span)
            pts.append(QPointF(x, y))

        color = QColor("#00E676") if self.is_up else QColor("#FF5252")

        # Fill gradient
        gpath = QPainterPath()
        gpath.moveTo(pts[0].x(), h - pad)
        for pt in pts:
            gpath.lineTo(pt)
        gpath.lineTo(pts[-1].x(), h - pad)
        gpath.closeSubpath()
        grad = QLinearGradient(0, 0, 0, h)
        grad.setColorAt(0.0, QColor(color.red(), color.green(), color.blue(), 60))
        grad.setColorAt(1.0, QColor(color.red(), color.green(), color.blue(), 0))
        p.fillPath(gpath, QBrush(grad))

        # Line
        lpath = QPainterPath()
        lpath.moveTo(pts[0])
        for pt in pts[1:]:
            lpath.lineTo(pt)
        p.setPen(QPen(color, 2))
        p.drawPath(lpath)

        # Axis labels
        p.setPen(QColor("#606080"))
        p.setFont(QFont("Segoe UI", 8))
        p.drawText(5, h - pad + 14, f"{mn:.2f}")
        p.drawText(5, pad, f"{mx:.2f}")


# Card
def make_card(title, value_id):
    frame = QFrame()
    frame.setStyleSheet("QFrame { background: #171727; border-radius: 8px; border: 1px solid #2A2A40; }")
    layout = QVBoxLayout(frame)
    layout.setContentsMargins(14, 10, 14, 10)
    lbl_title = QLabel(title)
    lbl_title.setStyleSheet("color: #8080A0; font-size: 10px; font-weight: 600; letter-spacing: 1px; border: none;")
    lbl_val = QLabel("—")
    lbl_val.setObjectName(value_id)
    lbl_val.setStyleSheet("color: #ECECFF; font-size: 18px; font-weight: bold; border: none;")
    layout.addWidget(lbl_title)
    layout.addWidget(lbl_val)
    return frame, lbl_val


# Main Window
class StockDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stock Market Dashboard")
        self.resize(1000, 620)
        self.watchlist = {"AAPL": 0.0, "MSFT": 0.0, "TSLA": 0.0}
        self.workers = []
        self.setup_ui()
        self.refresh_watchlist()

    def setup_ui(self):
        self.setStyleSheet("""
            QMainWindow, QWidget { background: #0A0A14; color: #DDDDF0; font-family: 'Segoe UI', Arial; font-size: 12px; }
            QLineEdit { background: #14142A; border: 1px solid #303050; padding: 7px 10px; border-radius: 6px; color: white; font-size: 12px; }
            QLineEdit:focus { border: 1px solid #5050FF; }
            QPushButton { background: #3A3AFF; color: white; border-radius: 6px; padding: 7px 16px; font-weight: bold; font-size: 12px; border: none; }
            QPushButton:hover { background: #5555FF; }
            QPushButton:pressed { background: #2828CC; }
            QPushButton#btn_refresh { background: #1A3A1A; color: #00E676; border: 1px solid #00E676; }
            QPushButton#btn_refresh:hover { background: #224422; }
            QTableWidget { background: #10101E; gridline-color: #1E1E30; border: 1px solid #1E1E30; border-radius: 6px; }
            QTableWidget::item { padding: 4px 8px; }
            QTableWidget::item:selected { background: #1E1E50; }
            QHeaderView::section { background: #14142A; color: #9090B0; font-weight: 600; font-size: 11px; border: none; padding: 6px; }
            QTextEdit { background: #0E0E1C; font-family: Consolas, monospace; color: #70A0A0; font-size: 11px; border: 1px solid #1E1E30; border-radius: 6px; }
            QLabel#title_lbl { color: #FFFFFF; font-size: 17px; font-weight: bold; }
            QLabel#sym_lbl { color: #6060C0; font-size: 12px; }
        """)

        root = QWidget()
        self.setCentralWidget(root)
        outer = QVBoxLayout(root)
        outer.setContentsMargins(16, 12, 16, 12)
        outer.setSpacing(10)

        # Header bar
        header = QHBoxLayout()
        logo = QLabel("📈  Stock Market Dashboard")
        logo.setStyleSheet("color: #FFFFFF; font-size: 18px; font-weight: bold;")
        header.addWidget(logo)
        header.addStretch()
        self.time_lbl = QLabel()
        self.time_lbl.setStyleSheet("color: #606080; font-size: 11px;")
        header.addWidget(self.time_lbl)
        outer.addLayout(header)

        # Clock timer
        self.clock = QTimer(self)
        self.clock.timeout.connect(self.tick_clock)
        self.clock.start(1000)
        self.tick_clock()

        # Divider
        div = QFrame()
        div.setFrameShape(QFrame.Shape.HLine)
        div.setStyleSheet("color: #1E1E30;")
        outer.addWidget(div)

        # Body
        body = QHBoxLayout()
        body.setSpacing(14)
        outer.addLayout(body)

        # LEFT panel
        left = QVBoxLayout()
        left.setSpacing(8)

        wl_hdr = QHBoxLayout()
        wl_title = QLabel("WATCHLIST")
        wl_title.setStyleSheet("color: #8080A0; font-weight: 700; font-size: 11px; letter-spacing: 1px;")
        btn_refresh = QPushButton("⟳ Refresh")
        btn_refresh.setObjectName("btn_refresh")
        btn_refresh.setFixedHeight(26)
        btn_refresh.clicked.connect(self.refresh_watchlist)
        wl_hdr.addWidget(wl_title)
        wl_hdr.addStretch()
        wl_hdr.addWidget(btn_refresh)
        left.addLayout(wl_hdr)

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["Symbol", "Price"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.itemDoubleClicked.connect(self.load_from_table)
        self.table.setMaximumHeight(200)
        left.addWidget(self.table)

        log_title = QLabel("DICT FUNCTION LOG")
        log_title.setStyleSheet("color: #8080A0; font-weight: 700; font-size: 11px; letter-spacing: 1px; margin-top: 6px;")
        left.addWidget(log_title)
        self.log_txt = QTextEdit()
        self.log_txt.setReadOnly(True)
        self.log_txt.setPlaceholderText("Fetch a stock to see dict() operation logs...")
        left.addWidget(self.log_txt)

        body.addLayout(left, stretch=2)

        # RIGHT panel
        right = QVBoxLayout()
        right.setSpacing(10)

        # Search bar
        search_row = QHBoxLayout()
        self.search_in = QLineEdit()
        self.search_in.setPlaceholderText("Enter ticker symbol   e.g.  AAPL  |  AMZN  |  BTC-USD")
        self.search_in.returnPressed.connect(self.search_ticker)
        btn_go = QPushButton("Fetch Details")
        btn_go.setFixedWidth(120)
        btn_go.clicked.connect(self.search_ticker)
        search_row.addWidget(self.search_in)
        search_row.addWidget(btn_go)
        right.addLayout(search_row)

        # Stock title
        title_row = QHBoxLayout()
        self.lbl_name = QLabel("Search or double-click a watchlist stock")
        self.lbl_name.setObjectName("title_lbl")
        self.lbl_sym = QLabel("")
        self.lbl_sym.setObjectName("sym_lbl")
        title_row.addWidget(self.lbl_name)
        title_row.addSpacing(10)
        title_row.addWidget(self.lbl_sym)
        title_row.addStretch()
        self.lbl_change = QLabel("")
        self.lbl_change.setStyleSheet("font-size: 14px; font-weight: bold;")
        title_row.addWidget(self.lbl_change)
        right.addLayout(title_row)

        # Chart
        self.chart = LineChart()
        self.chart.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        right.addWidget(self.chart)

        # Stat cards row
        cards_row = QHBoxLayout()
        cards_row.setSpacing(10)
        self.frame_price, self.card_price = make_card("CURRENT PRICE", "card_price")
        self.frame_high,  self.card_high  = make_card("DAY HIGH",      "card_high")
        self.frame_low,   self.card_low   = make_card("DAY LOW",       "card_low")
        self.frame_vol,   self.card_vol   = make_card("VOLUME",        "card_vol")
        self.frame_prev,  self.card_prev  = make_card("PREV CLOSE",    "card_prev")
        for frame in [self.frame_price, self.frame_high, self.frame_low,
                      self.frame_vol, self.frame_prev]:
            cards_row.addWidget(frame)
        right.addLayout(cards_row)

        body.addLayout(right, stretch=3)

    def tick_clock(self):
        self.time_lbl.setText(datetime.now().strftime("  %A, %d %b %Y   %H:%M:%S"))

    def search_ticker(self):
        sym = self.search_in.text().strip().upper()
        if sym:
            self.fetch_data(sym)

    def load_from_table(self, item):
        sym = self.table.item(item.row(), 0).text()
        self.fetch_data(sym)

    def fetch_data(self, sym):
        self.log_txt.clear()
        self.log_txt.append(f"→ Fetching live data for {sym}...")
        w = ApiWorker(sym)
        w.finished.connect(self.on_success)
        w.error.connect(lambda e: QMessageBox.warning(self, "Fetch Error", f"Could not retrieve data:\n{e}"))
        w.start()
        self.workers.append(w)

    def on_success(self, data):
        sym   = data.get("symbol", "")
        price = data.get("price", 0.0) or 0.0
        prev  = data.get("prev_close", 0.0) or 0.0
        high  = data.get("high", 0.0) or 0.0
        low   = data.get("low", 0.0) or 0.0
        vol   = data.get("volume", 0) or 0
        curr  = data.get("currency", "USD")
        name  = data.get("name", sym)
        hist  = data.get("history", {})

        # Update watchlist
        if sym in self.watchlist:
            self.watchlist.update({sym: price})
            self.update_table()

        change = price - prev if prev else 0.0
        pct = (change / prev * 100) if prev else 0.0
        is_up = change >= 0
        arrow = "▲" if is_up else "▼"
        chg_color = "#00E676" if is_up else "#FF5252"

        # Labels
        self.lbl_name.setText(name)
        self.lbl_sym.setText(f"({sym})  ·  {curr}")
        self.lbl_change.setText(f"{arrow} {change:+.2f}  ({pct:+.2f}%)")
        self.lbl_change.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {chg_color};")

        # Cards
        self.card_price.setText(f"{price:.2f}")
        self.card_price.setStyleSheet(f"color: {chg_color}; font-size: 20px; font-weight: bold; border: none;")
        self.card_high.setText(f"{high:.2f}")
        self.card_low.setText(f"{low:.2f}")
        self.card_vol.setText(f"{vol:,}")
        self.card_prev.setText(f"{prev:.2f}")

        # Log
        self.log_txt.append(f"1. dict.get()        → symbol='{sym}', price={price:.2f}")
        self.log_txt.append(f"2. Dict Comprehension → {len(hist)} clean data points from history")
        self.log_txt.append(f"3. dict.keys()        → meta has {len(data.get('keys', []))} fields")
        self.log_txt.append(f"4. dict.update()      → watchlist['{sym}'] = {price:.2f}")
        self.log_txt.append(f"5. dict.items()       → populating table rows for {len(self.watchlist)} entries")
        self.log_txt.append(f"6. Computed change   → {change:+.4f}  ({pct:+.2f}%)")

        # Chart
        prices = list(hist.values())
        self.chart.set_data(prices, is_up)

    def refresh_watchlist(self):
        self.queue = list(self.watchlist.keys())
        self._process_queue()

    def _process_queue(self):
        if not self.queue:
            self.update_table()
            return
        sym = self.queue.pop(0)
        w = ApiWorker(sym)
        w.finished.connect(lambda d: [
            self.watchlist.update({d.get("symbol", sym): d.get("price", 0.0) or 0.0}),
            self._process_queue()
        ])
        w.error.connect(lambda _: self._process_queue())
        w.start()
        self.workers.append(w)

    def update_table(self):
        self.table.setRowCount(0)
        for sym, price in self.watchlist.items():
            r = self.table.rowCount()
            self.table.insertRow(r)
            sym_item = QTableWidgetItem(sym)
            sym_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            price_item = QTableWidgetItem(f"${price:.2f}" if price else "Loading...")
            price_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            if price:
                price_item.setForeground(QColor("#A0D0FF"))
            self.table.setItem(r, 0, sym_item)
            self.table.setItem(r, 1, price_item)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    win = StockDashboard()
    win.show()
    sys.exit(app.exec())
