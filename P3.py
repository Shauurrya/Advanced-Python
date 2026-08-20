import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QFormLayout, QLabel, QLineEdit, QComboBox,
    QDoubleSpinBox, QSpinBox, QCheckBox, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox
)
from PyQt6.QtCore import Qt, QRegularExpression
from PyQt6.QtGui import QRegularExpressionValidator

class StockDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stock Market Dashboard")
        self.resize(850, 500)
        self.portfolio = []
        self.setup_ui()
        self.add_mock_data()
        self.refresh_ui()

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        
        # 1. Main vertical layout
        main_layout = QVBoxLayout(central)
        
        # 2. KPI metrics grid layout
        kpi_layout = QGridLayout()
        self.lbl_total_val = QLabel("Total Portfolio Value: Rs. 0.00")
        self.lbl_total_val.setStyleSheet("font-size: 14px; font-weight: bold; color: #00aa7f;")
        self.lbl_asset_count = QLabel("Total Assets: 0")
        self.lbl_asset_count.setStyleSheet("font-size: 14px; font-weight: bold; color: #5555ff;")
        kpi_layout.addWidget(self.lbl_total_val, 0, 0)
        kpi_layout.addWidget(self.lbl_asset_count, 0, 1)
        main_layout.addLayout(kpi_layout)
        
        # 3. Main body horizontal layout (Split left/right)
        body_layout = QHBoxLayout()
        main_layout.addLayout(body_layout)
        
        # Left Side: Form Container & Form Layout (4th Layout Manager)
        form_widget = QWidget()
        form_layout = QFormLayout(form_widget)
        body_layout.addWidget(form_widget, stretch=1)
        
        # Inputs (Widgets to collect user inputs)
        self.txt_symbol = QLineEdit()
        self.txt_symbol.setPlaceholderText("e.g. AAPL")
        self.txt_symbol.setValidator(QRegularExpressionValidator(QRegularExpression("^[a-zA-Z]{1,5}$")))
        
        self.cmb_type = QComboBox()
        self.cmb_type.addItems(["Stock", "Option"])
        
        self.spn_price = QDoubleSpinBox()
        self.spn_price.setRange(0.01, 100000.0)
        self.spn_price.setValue(100.0)
        self.spn_price.setPrefix("Rs. ")
        
        self.lbl_qty = QLabel("Quantity:")
        self.spn_qty = QSpinBox()
        self.spn_qty.setRange(1, 1000000)
        self.spn_qty.setValue(10)
        
        self.chk_watchlist = QCheckBox("Watchlist Item")
        
        form_layout.addRow("Ticker Symbol:", self.txt_symbol)
        form_layout.addRow("Asset Type:", self.cmb_type)
        form_layout.addRow("Price:", self.spn_price)
        form_layout.addRow(self.lbl_qty, self.spn_qty)
        form_layout.addRow("Watchlist Only:", self.chk_watchlist)
        
        # Action Buttons Layout
        btn_layout = QHBoxLayout()
        self.btn_submit = QPushButton("Submit")
        self.btn_clear = QPushButton("Clear Form")
        self.btn_exit = QPushButton("Exit")
        btn_layout.addWidget(self.btn_submit)
        btn_layout.addWidget(self.btn_clear)
        btn_layout.addWidget(self.btn_exit)
        form_layout.addRow(btn_layout)
        
        # Right Side: Table View & Search
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        body_layout.addWidget(right_widget, stretch=2)
        
        self.txt_search = QLineEdit()
        self.txt_search.setPlaceholderText("🔍 Search symbol...")
        right_layout.addWidget(self.txt_search)
        
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["Symbol", "Type", "Price", "Qty", "Watchlist", "Value"])
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        right_layout.addWidget(self.table)
        
        # Connections
        self.btn_submit.clicked.connect(self.add_asset)
        self.btn_clear.clicked.connect(self.clear_form)
        self.btn_exit.clicked.connect(self.close)
        self.cmb_type.currentIndexChanged.connect(self.on_type_changed)
        self.txt_search.textChanged.connect(self.filter_table)
        self.txt_symbol.textChanged.connect(self.on_symbol_changed)

    # Event handling overrides (Requirement: 3 methods)
    def closeEvent(self, event):
        reply = QMessageBox.question(
            self, "Confirm Exit", "Are you sure you want to exit?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.add_asset()
        elif event.key() == Qt.Key.Key_Escape:
            self.clear_form()
            self.table.clearSelection()
        else:
            super().keyPressEvent(event)

    def mousePressEvent(self, event):
        self.table.clearSelection()
        super().mousePressEvent(event)

    # Slots & Helpers
    def on_symbol_changed(self, text):
        self.txt_symbol.blockSignals(True)
        self.txt_symbol.setText(text.upper())
        self.txt_symbol.blockSignals(False)

    def on_type_changed(self):
        label = "Contracts:" if self.cmb_type.currentText() == "Option" else "Quantity:"
        self.lbl_qty.setText(label)

    def clear_form(self):
        self.txt_symbol.clear()
        self.cmb_type.setCurrentIndex(0)
        self.spn_price.setValue(100.0)
        self.spn_qty.setValue(10)
        self.chk_watchlist.setChecked(False)

    def add_asset(self):
        symbol = self.txt_symbol.text().strip().upper()
        if not symbol:
            QMessageBox.warning(self, "Validation Warning", "Ticker symbol cannot be empty.")
            self.txt_symbol.setFocus()
            return
        
        asset = {
            "symbol": symbol,
            "type": self.cmb_type.currentText(),
            "price": self.spn_price.value(),
            "qty": self.spn_qty.value(),
            "watchlist": self.chk_watchlist.isChecked()
        }
        self.portfolio.append(asset)
        QMessageBox.information(self, "Success", f"Asset {symbol} successfully added.")
        self.clear_form()
        self.refresh_ui()

    def filter_table(self):
        self.refresh_ui()

    def refresh_ui(self):
        self.table.setRowCount(0)
        search_query = self.txt_search.text().strip().upper()
        total_val = 0.0
        
        for asset in self.portfolio:
            if search_query and search_query not in asset["symbol"]:
                continue
                
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            # Calculate value
            val = 0.0 if asset["watchlist"] else asset["price"] * asset["qty"]
            if asset["type"] == "Option" and not asset["watchlist"]:
                val *= 100.0
            
            total_val += val
            
            self.table.setItem(row, 0, QTableWidgetItem(asset["symbol"]))
            self.table.setItem(row, 1, QTableWidgetItem(asset["type"]))
            self.table.setItem(row, 2, QTableWidgetItem(f"Rs. {asset['price']:.2f}"))
            self.table.setItem(row, 3, QTableWidgetItem(str(asset["qty"])))
            self.table.setItem(row, 4, QTableWidgetItem("Yes" if asset["watchlist"] else "No"))
            self.table.setItem(row, 5, QTableWidgetItem(f"Rs. {val:,.2f}" if val > 0 else "-"))
            
        self.lbl_total_val.setText(f"Total Portfolio Value: Rs. {total_val:,.2f}")
        self.lbl_asset_count.setText(f"Total Assets: {len(self.portfolio)}")

    def add_mock_data(self):
        self.portfolio = [
            {"symbol": "AAPL", "type": "Stock", "price": 185.25, "qty": 40, "watchlist": False},
            {"symbol": "MSFT", "type": "Stock", "price": 420.50, "qty": 15, "watchlist": False},
            {"symbol": "NVDA", "type": "Option", "price": 15.50, "qty": 5, "watchlist": False},
            {"symbol": "AMD", "type": "Stock", "price": 160.00, "qty": 0, "watchlist": True}
        ]

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StockDashboard()
    window.show()
    sys.exit(app.exec())
