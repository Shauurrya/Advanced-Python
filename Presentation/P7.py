import sys
import os
import re
import shutil
from datetime import datetime

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QLineEdit,
    QPushButton, QComboBox, QSpinBox, QDoubleSpinBox,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QHBoxLayout,
    QGridLayout, QMessageBox, QGroupBox, QHeaderView
)
from PyQt6.QtCore import Qt


DATA_FILE = "stocks.txt"
BACKUP_FILE = "stocks_backup.txt"


def validate_stock_id(stock_id):
    return re.fullmatch(r"STK\d{3,6}", stock_id) is not None


def validate_company_name(company):
    return re.fullmatch(r"[A-Za-z0-9 .,&()-]{2,50}", company) is not None


def validate_symbol(symbol):
    return re.fullmatch(r"[A-Z]{1,10}", symbol) is not None


def validate_email(email):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    return re.fullmatch(pattern, email) is not None


def validate_date(date_value):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_value):
        return False

    try:
        datetime.strptime(date_value, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_inputs(stock_id, company, symbol, price,
                    quantity, purchase_date, email):
    errors = []

    if not validate_stock_id(stock_id):
        errors.append("Stock ID must be like STK001")

    if not validate_company_name(company):
        errors.append("Enter a valid company name")

    if not validate_symbol(symbol):
        errors.append("Stock symbol must contain uppercase letters only")

    if price <= 0:
        errors.append("Price must be greater than 0")

    if quantity <= 0:
        errors.append("Quantity must be greater than 0")

    if not validate_date(purchase_date):
        errors.append("Date must be in YYYY-MM-DD format")

    if not validate_email(email):
        errors.append("Enter a valid email address")

    return errors


def create_file():
    try:
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w+") as file:
                file.write("")
                file.seek(0)
                file.tell()
        return True

    except Exception:
        return False


def read_records():
    records = []

    try:
        if not os.path.exists(DATA_FILE):
            return records

        with open(DATA_FILE, "r") as file:
            lines = file.readlines()

            for line in lines:
                line = line.strip()

                if line:
                    record = line.split("|")

                    if len(record) == 7:
                        records.append(record)

        return records

    except Exception:
        return []


def append_record(stock_id, company, symbol, price,
                  quantity, purchase_date, email):
    try:
        record = (
            f"{stock_id}|{company}|{symbol}|{price}|"
            f"{quantity}|{purchase_date}|{email}\n"
        )

        with open(DATA_FILE, "a") as file:
            file.write(record)

        return True, "Stock record added successfully"

    except Exception as error:
        return False, f"Error: {error}"


def search_record(stock_id):
    try:
        if not os.path.exists(DATA_FILE):
            return None

        with open(DATA_FILE, "r") as file:
            while True:
                line = file.readline()

                if not line:
                    break

                record = line.strip().split("|")

                if len(record) == 7 and record[0] == stock_id:
                    return record

        return None

    except Exception:
        return None


def update_record(stock_id, company, symbol, price,
                  quantity, purchase_date, email):
    try:
        records = read_records()
        updated_records = []
        found = False

        for record in records:
            if record[0] == stock_id:
                updated_records.append(
                    f"{stock_id}|{company}|{symbol}|{price}|"
                    f"{quantity}|{purchase_date}|{email}\n"
                )
                found = True
            else:
                updated_records.append("|".join(record) + "\n")

        if not found:
            return False, "Stock record not found"

        with open(DATA_FILE, "r+") as file:
            file.seek(0)
            file.writelines(updated_records)
            file.truncate()
            file.tell()

        return True, "Stock record updated successfully"

    except Exception as error:
        return False, f"Error: {error}"


def delete_record(stock_id):
    try:
        records = read_records()
        updated_records = []
        found = False

        for record in records:
            if record[0] == stock_id:
                found = True
            else:
                updated_records.append("|".join(record) + "\n")

        if not found:
            return False, "Stock record not found"

        with open(DATA_FILE, "w") as file:
            file.writelines(updated_records)

        return True, "Stock record deleted successfully"

    except Exception as error:
        return False, f"Error: {error}"


def create_backup():
    try:
        if not os.path.exists(DATA_FILE):
            return False, "Data file does not exist"

        with open(DATA_FILE, "r") as source:
            content = source.read()

        with open(BACKUP_FILE, "w") as backup:
            backup.write(content)

        return True, "Backup created successfully"

    except Exception as error:
        return False, f"Error: {error}"


class StockMarketDashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        create_file()

        self.setWindowTitle("Stock Market Dashboard")
        self.setMinimumSize(1200, 700)

        self.setup_ui()
        self.load_records()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        title = QLabel("📈 Stock Market Dashboard")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "font-size: 28px; font-weight: bold; padding: 15px;"
        )
        main_layout.addWidget(title)

        form_group = QGroupBox("Stock Details")
        form_layout = QGridLayout()

        self.stock_id_input = QLineEdit()
        self.stock_id_input.setPlaceholderText("Example: STK001")

        self.company_input = QLineEdit()
        self.company_input.setPlaceholderText("Example: Tata Motors")

        self.symbol_input = QLineEdit()
        self.symbol_input.setPlaceholderText("Example: TATAMOTORS")

        self.price_input = QDoubleSpinBox()
        self.price_input.setRange(0, 10000000)
        self.price_input.setDecimals(2)
        self.price_input.setPrefix("₹ ")

        self.quantity_input = QSpinBox()
        self.quantity_input.setRange(0, 100000000)

        self.date_input = QLineEdit()
        self.date_input.setPlaceholderText("YYYY-MM-DD")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Example: investor@email.com")

        form_layout.addWidget(QLabel("Stock ID:"), 0, 0)
        form_layout.addWidget(self.stock_id_input, 0, 1)

        form_layout.addWidget(QLabel("Company Name:"), 0, 2)
        form_layout.addWidget(self.company_input, 0, 3)

        form_layout.addWidget(QLabel("Stock Symbol:"), 1, 0)
        form_layout.addWidget(self.symbol_input, 1, 1)

        form_layout.addWidget(QLabel("Current Price:"), 1, 2)
        form_layout.addWidget(self.price_input, 1, 3)

        form_layout.addWidget(QLabel("Quantity:"), 2, 0)
        form_layout.addWidget(self.quantity_input, 2, 1)

        form_layout.addWidget(QLabel("Purchase Date:"), 2, 2)
        form_layout.addWidget(self.date_input, 2, 3)

        form_layout.addWidget(QLabel("Investor Email:"), 3, 0)
        form_layout.addWidget(self.email_input, 3, 1, 1, 3)

        form_group.setLayout(form_layout)
        main_layout.addWidget(form_group)

        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Record")
        self.search_button = QPushButton("Search")
        self.update_button = QPushButton("Update")
        self.delete_button = QPushButton("Delete")
        self.view_button = QPushButton("View All")
        self.backup_button = QPushButton("Create Backup")
        self.clear_button = QPushButton("Clear Input")

        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.search_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.view_button)
        button_layout.addWidget(self.backup_button)
        button_layout.addWidget(self.clear_button)

        main_layout.addLayout(button_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "Stock ID",
            "Company Name",
            "Stock Symbol",
            "Current Price",
            "Quantity",
            "Purchase Date",
            "Investor Email"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        main_layout.addWidget(self.table)

        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet(
            "padding: 8px; font-weight: bold;"
        )
        main_layout.addWidget(self.status_label)

        self.add_button.clicked.connect(self.add_stock)
        self.search_button.clicked.connect(self.search_stock)
        self.update_button.clicked.connect(self.update_stock)
        self.delete_button.clicked.connect(self.delete_stock)
        self.view_button.clicked.connect(self.load_records)
        self.backup_button.clicked.connect(self.backup_data)
        self.clear_button.clicked.connect(self.clear_inputs)

        self.table.cellClicked.connect(self.load_selected_record)

    def get_input_data(self):
        return (
            self.stock_id_input.text().strip().upper(),
            self.company_input.text().strip(),
            self.symbol_input.text().strip().upper(),
            self.price_input.value(),
            self.quantity_input.value(),
            self.date_input.text().strip(),
            self.email_input.text().strip()
        )

    def validate_form(self):
        data = self.get_input_data()

        errors = validate_inputs(*data)

        if errors:
            QMessageBox.warning(
                self,
                "Validation Error",
                "\n".join(errors)
            )
            return None

        return data

    def add_stock(self):
        data = self.validate_form()

        if not data:
            return

        stock_id = data[0]

        if search_record(stock_id):
            QMessageBox.warning(
                self,
                "Error",
                "Stock ID already exists"
            )
            return

        success, message = append_record(*data)

        if success:
            self.show_message("Success", message)
            self.clear_inputs()
            self.load_records()
        else:
            self.show_message("Error", message, True)

    def search_stock(self):
        stock_id = self.stock_id_input.text().strip().upper()

        if not validate_stock_id(stock_id):
            QMessageBox.warning(
                self,
                "Validation Error",
                "Enter Stock ID in format STK001"
            )
            return

        record = search_record(stock_id)

        if record:
            self.display_records([record])
            self.fill_inputs(record)
            self.status_label.setText(
                f"Record found: {stock_id}"
            )
        else:
            QMessageBox.information(
                self,
                "Not Found",
                "Stock record not found"
            )

    def update_stock(self):
        data = self.validate_form()

        if not data:
            return

        success, message = update_record(*data)

        if success:
            self.show_message("Success", message)
            self.clear_inputs()
            self.load_records()
        else:
            self.show_message("Error", message, True)

    def delete_stock(self):
        stock_id = self.stock_id_input.text().strip().upper()

        if not validate_stock_id(stock_id):
            QMessageBox.warning(
                self,
                "Validation Error",
                "Enter a valid Stock ID"
            )
            return

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Delete record {stock_id}?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if confirm == QMessageBox.StandardButton.Yes:
            success, message = delete_record(stock_id)

            if success:
                self.show_message("Success", message)
                self.clear_inputs()
                self.load_records()
            else:
                self.show_message("Error", message, True)

    def backup_data(self):
        success, message = create_backup()

        if success:
            self.show_message("Success", message)
        else:
            self.show_message("Error", message, True)

    def load_records(self):
        records = read_records()
        self.display_records(records)
        self.status_label.setText(
            f"Total Stock Records: {len(records)}"
        )

    def display_records(self, records):
        self.table.setRowCount(len(records))

        for row_index, record in enumerate(records):
            for column_index, value in enumerate(record):
                item = QTableWidgetItem(value)

                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )

                self.table.setItem(
                    row_index,
                    column_index,
                    item
                )

    def load_selected_record(self, row, column):
        record = []

        for column_index in range(7):
            item = self.table.item(row, column_index)

            if item:
                record.append(item.text())

        if len(record) == 7:
            self.fill_inputs(record)

    def fill_inputs(self, record):
        self.stock_id_input.setText(record[0])
        self.company_input.setText(record[1])
        self.symbol_input.setText(record[2])
        self.price_input.setValue(float(record[3]))
        self.quantity_input.setValue(int(record[4]))
        self.date_input.setText(record[5])
        self.email_input.setText(record[6])

    def clear_inputs(self):
        self.stock_id_input.clear()
        self.company_input.clear()
        self.symbol_input.clear()
        self.price_input.setValue(0)
        self.quantity_input.setValue(0)
        self.date_input.clear()
        self.email_input.clear()
        self.stock_id_input.setFocus()

    def show_message(self, title, message, is_error=False):
        if is_error:
            QMessageBox.critical(self, title, message)
        else:
            QMessageBox.information(self, title, message)

        self.status_label.setText(message)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = StockMarketDashboard()
    window.show()

    sys.exit(app.exec())