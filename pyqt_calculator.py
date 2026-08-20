import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QGridLayout, QPushButton, QLineEdit

# Simple Grid-based Calculator using PyQt6
class SimpleCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    # Initialize layout and widgets
    def init_ui(self):
        self.setWindowTitle("Simple Calculator")
        self.resize(300, 350)

        # Vertical layout for display and buttons
        layout = QVBoxLayout()

        # Input display widget
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setStyleSheet("font-size: 20px; padding: 10px; text-align: right;")
        layout.addWidget(self.display)

        # Grid layout for buttons
        grid_layout = QGridLayout()

        # Button positions in the grid
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
            ('C', 4, 0)
        ]

        # Instantiate buttons and add them to grid
        for text, row, col in buttons:
            button = QPushButton(text)
            button.setStyleSheet("font-size: 16px; padding: 12px;")
            
            # Assign click handlers
            if text == '=':
                button.clicked.connect(self.evaluate_expression)
            elif text == 'C':
                button.clicked.connect(self.clear_display)
            else:
                button.clicked.connect(lambda checked, t=text: self.press_key(t))
                
            grid_layout.addWidget(button, row, col)

        layout.addLayout(grid_layout)
        self.setLayout(layout)

    # Append clicked key to display
    def press_key(self, char):
        self.display.setText(self.display.text() + char)

    # Clear current display
    def clear_display(self):
        self.display.clear()

    # Safely evaluate result with validation
    def evaluate_expression(self):
        expr = self.display.text().strip()
        if not expr:
            return
        
        try:
            # Validate allowed characters to prevent security issues with eval
            for char in expr:
                if char not in "0123456789+-*/.":
                    raise ValueError()
            
            # Evaluate expression
            result = eval(expr)
            self.display.setText(str(result))
        except ZeroDivisionError:
            self.display.setText("Error: Division by zero")
        except Exception:
            self.display.setText("Error: Invalid Input")

# Application execution
if __name__ == "__main__":
    app = QApplication(sys.argv)
    calc = SimpleCalculator()
    calc.show()
    sys.exit(app.exec())
