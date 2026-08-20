import re

# Custom exception for input validation errors
class InvalidInputError(Exception):
    pass

# User database stored in-memory
users_db = {}

# re.compile: Pre-compiling the email validation regex pattern
EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

# Registration function validating fields using regular expressions
def register_user(username, email, phone, password):
    # 1. re.match: Validate username starts with an alphabetic letter
    if not re.match(r"^[a-zA-Z]", username):
        raise InvalidInputError("Username must start with a letter.")

    # 2. re.fullmatch: Validate username length (5-12) and alphanumeric constraint
    if not re.fullmatch(r"^[a-zA-Z0-9]{5,12}$", username):
        raise InvalidInputError("Username must be alphanumeric and 5 to 12 characters long.")

    # 3. re.fullmatch (with precompiled pattern): Validate email address format
    if not EMAIL_PATTERN.fullmatch(email):
        raise InvalidInputError("Invalid email format.")

    # 4. re.split: Split the email on '@' to extract domain name
    email_parts = re.split(r"@", email)
    domain = email_parts[1]

    # 5. re.findall: Extract all digits from phone string to verify digit count
    digits = re.findall(r"\d", phone)
    if len(digits) != 10 or len(phone) != 10:
        raise InvalidInputError("Phone number must contain exactly 10 digits.")

    # 6. Password checks using length and re.search
    if len(password) < 8:
        raise InvalidInputError("Password must be at least 8 characters long.")

    # re.search: Find if password contains at least one numeric digit
    if not re.search(r"\d", password):
        raise InvalidInputError("Password must contain at least one digit.")

    # re.search: Find if password contains at least one special character
    if not re.search(r"[@$!%*?&]", password):
        raise InvalidInputError("Password must contain at least one special character (@$!%*?&).")

    if username in users_db:
        raise InvalidInputError("Username already exists.")

    # 7. re.sub: Mask the password characters with '*' for display logs
    masked_password = re.sub(r".", "*", password)

    # Save to dictionary database
    users_db[username] = {"email": email, "phone": phone, "password": password}
    print(f"\n[Success] Registration successful for: {username}")
    print(f"Masked Password: {masked_password}")
    print(f"Domain registered: {domain}")

# Login function with validation
def login_user(username, password):
    if username not in users_db:
        raise InvalidInputError("Username not found.")

    if users_db[username]["password"] != password:
        raise InvalidInputError("Incorrect password.")

    print(f"[Success] Login successful! Welcome back, {username}.")

# Test execution scenarios
if __name__ == "__main__":
    print("=== Stock Market Dashboard Registration & Login System ===")
    
    test_cases = [
        ("123john", "john@stocktrade.com", "1234567890", "Pass123!", "Username starting with a digit"),
        ("john", "john@stocktrade.com", "1234567890", "Pass123!", "Username too short"),
        ("johndoe", "john_stocktrade.com", "1234567890", "Pass123!", "Invalid email format"),
        ("johndoe", "john@stocktrade.com", "12345-6789", "Pass123!", "Phone containing non-digits"),
        ("johndoe", "john@stocktrade.com", "1234567890", "Password123", "Password missing special char"),
        ("johndoe", "john@stocktrade.com", "1234567890", "Pass123!", "Valid Registration"),
        ("johndoe", "john@stocktrade.com", "1234567890", "Pass123!", "Duplicate Registration")
    ]

    print("\n--- Running Registration Tests ---")
    for username, email, phone, password, desc in test_cases:
        print(f"\nTest: {desc} ({username})")
        try:
            register_user(username, email, phone, password)
        except InvalidInputError as e:
            print(f"[Registration Error] {e}")

    print("\n--- Running Login Tests ---")
    try:
        login_user("johndoe", "WrongPass123")
    except InvalidInputError as e:
        print(f"[Login Error] {e}")

    try:
        login_user("johndoe", "Pass123!")
    except InvalidInputError as e:
        print(f"[Login Error] {e}")
