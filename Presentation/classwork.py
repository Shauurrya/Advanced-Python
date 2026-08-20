import os

file_path = r"D:\2026-27 Odd\BCA306-5 Advanced Python - 5BCA B\Programs\test123.txt"

# Create and write to file
with open(file_path, "w+") as f:
    f.write("Hello World\n")
    f.write("Welcome to Advanced Python\n")
    f.write("File Handling Practical\n")

    # Move pointer to beginning
    f.seek(0)

    print("----- Entire File -----")
    text = f.read()
    print(text)

    # File statistics
    print("Character Count :", len(text))
    print("Word Count      :", len(text.split()))
    print("Line Count      :", len(text.splitlines()))

    # Current file pointer
    print("Current Position:", f.tell())

# Append additional data
with open(file_path, "a") as f:
    f.write("\nThis line is appended.")

# Read file line by line
with open(file_path, "r") as f:
    print("\n----- Line by Line -----")
    line_no = 1
    for line in f:
        print(f"Line {line_no}: {line.strip()}")
        line_no += 1

# Read all lines into a list
with open(file_path, "r") as f:
    lines = f.readlines()

print("\n----- List of Lines -----")
print(lines)

# Display file information
print("\n----- File Information -----")
print("File Exists :", os.path.exists(file_path))
print("File Size   :", os.path.getsize(file_path), "bytes")










