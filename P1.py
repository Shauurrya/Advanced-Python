import math
from abc import ABC, abstractmethod

# OOP Domain: Stock Market Assets
# Abstract Base Class representing a financial asset
class Asset(ABC):
    def __init__(self, symbol, price):
        self.symbol = symbol  # Ticker symbol
        self.price = price    # Current market price

    # Abstract Method to calculate holding value
    @abstractmethod
    def calculate_value(self):
        pass

    # Method to display asset information
    def display_info(self):
        print(f"Asset Symbol: {self.symbol:<10} | Market Price: ${self.price:>8.2f}")

# Derived Class representing Standard Stocks
class Stock(Asset):
    def __init__(self, symbol, price, shares):
        super().__init__(symbol, price)
        self.shares = shares  # Quantity of shares owned

    # Concrete implementation of abstract method
    def calculate_value(self):
        return self.price * self.shares

# Derived Class representing Options Contracts
class Option(Asset):
    def __init__(self, symbol, price, contracts):
        super().__init__(symbol, price)
        self.contracts = contracts  # Quantity of option contracts

    # Concrete implementation of abstract method (contract multiplier of 100)
    def calculate_value(self):
        return self.price * self.contracts * 100


# Classwork Shapes Area Calculator
# Abstract Base Class representing a shape
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

# Derived Class for Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

# Derived Class for Rectangle
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Derived Class for Square
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

# Derived Class for Triangle
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Program Demonstration
if __name__ == "__main__":
    print("--- P1: OOP CONCEPTS DEMONSTRATION (STOCK PORTFOLIO) ---")
    
    # Instantiate multiple derived class objects
    aapl_stock = Stock("AAPL", 185.50, 50)
    tsla_stock = Stock("TSLA", 260.00, 20)
    msft_option = Option("MSFT CALL", 12.25, 5)

    # Store objects in a polymorphic collection
    portfolio = [aapl_stock, tsla_stock, msft_option]

    # Demonstrate polymorphism by calling same method on all elements
    for asset in portfolio:
        asset.display_info()
        print(f" -> Portfolio Holding Value: ${asset.calculate_value():,.2f}\n")

    print("\n--- P1 CLASSWORK: SHAPES AREA CALCULATOR ---")
    
    # Instantiate shapes and calculate area polymorphically
    shapes = [
        Circle(5),
        Rectangle(4, 6),
        Square(4),
        Triangle(6, 4)
    ]
    
    for shape in shapes:
        print(f"Shape: {shape.__class__.__name__:<10} | Area: {shape.area():.2f}")
