import sys

# Class to manage library book records
class library:
    def __init__(self):
        # Store book records: Key is Book ID, Value is dict of Book Name and Author Name
        self.books = {}

    # Method to add a new book
    def add_book(self, book_id, book_name, author_name):
        if book_id in self.books:
            print(f"Error: Book ID '{book_id}' already exists.")
            return False
        self.books[book_id] = {
            'Book Name': book_name,
            'Author Name': author_name
        }
        print(f"Success: Book '{book_name}' added with ID '{book_id}'.")
        return True

    # Method to update an existing book's details
    def update_book(self, book_id, book_name=None, author_name=None):
        if book_id not in self.books:
            print(f"Error: Book ID '{book_id}' not found.")
            return False
        if book_name:
            self.books[book_id]['Book Name'] = book_name
        if author_name:
            self.books[book_id]['Author Name'] = author_name
        print(f"Success: Book ID '{book_id}' updated.")
        return True

    # Method to delete a book record
    def delete_book(self, book_id):
        if book_id not in self.books:
            print(f"Error: Book ID '{book_id}' not found.")
            return False
        removed = self.books.pop(book_id)
        print(f"Success: Book '{removed['Book Name']}' (ID: '{book_id}') deleted.")
        return True

    # Method to search for a book using Book ID
    def search_book(self, book_id):
        if book_id in self.books:
            book = self.books[book_id]
            print(f"Found - ID: {book_id} | Name: {book['Book Name']} | Author: {book['Author Name']}")
            return book
        print(f"Error: Book ID '{book_id}' not found.")
        return None

    # Method to display all book records
    def display_books(self):
        if not self.books:
            print("No books available in the library.")
            return
        print("\n--- Library Books ---")
        for book_id, details in self.books.items():
            print(f"ID: {book_id} | Name: {details['Book Name']} | Author: {details['Author Name']}")

# Run the sequential test scenario
def run_test_scenario():
    lib = library()
    print("=== STARTING TEST SCENARIO ===")
    
    # 1. Add three books
    print("\n[Step 1] Adding books...")
    lib.add_book("B101", "Python Programming", "Reema Thareja")
    lib.add_book("B102", "Data Structures", "Narasimha Karumanchi")
    lib.add_book("B103", "Computer Networks", "Behrouz Forouzan")

    # 2. Update author of B102
    print("\n[Step 2] Updating Book B102...")
    lib.update_book("B102", author_name="Updated Author Name")

    # 3. Search for B101
    print("\n[Step 3] Searching Book B101...")
    lib.search_book("B101")

    # 4. Delete B103
    print("\n[Step 4] Deleting Book B103...")
    lib.delete_book("B103")

    # 5. Display remaining books
    print("\n[Step 5] Displaying all books:")
    lib.display_books()
    print("\n=== TEST SCENARIO COMPLETED ===\n")

# Main interactive menu-driven loop
def main():
    # If standard inputs are not interactive (like in automated runner), run test scenario
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_test_scenario()
        return

    lib = library()
    while True:
        print("\nLIBRARY MANAGEMENT SYSTEM")
        print("1. Add Book")
        print("2. Update Book")
        print("3. Delete Book")
        print("4. Search Book")
        print("5. Display All Books")
        print("6. Exit")
        
        try:
            choice = input("Enter your choice: ").strip()
            if choice == '1':
                bid = input("Enter Book ID: ").strip()
                name = input("Enter Book Name: ").strip()
                author = input("Enter Author Name: ").strip()
                lib.add_book(bid, name, author)
            elif choice == '2':
                bid = input("Enter Book ID to Update: ").strip()
                name = input("Enter New Book Name (leave blank to skip): ").strip()
                author = input("Enter New Author Name (leave blank to skip): ").strip()
                lib.update_book(bid, name if name else None, author if author else None)
            elif choice == '3':
                bid = input("Enter Book ID to Delete: ").strip()
                lib.delete_book(bid)
            elif choice == '4':
                bid = input("Enter Book ID to Search: ").strip()
                lib.search_book(bid)
            elif choice == '5':
                lib.display_books()
            elif choice == '6':
                print("Exiting Library Management System. Goodbye!")
                break
            else:
                print("Invalid choice! Please select between 1 and 6.")
        except (KeyboardInterrupt, EOFError):
            print("\nSystem interrupted. Exiting.")
            break

if __name__ == "__main__":
    # If run without arguments, run the test scenario first, then enter interactive mode
    # This ensures both execution requirements are satisfied
    if len(sys.argv) == 1:
        run_test_scenario()
    main()
