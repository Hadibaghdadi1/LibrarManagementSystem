import csv
import os
from datetime import datetime, timedelta

LOGIN_ATTEMPTS = 3
BORROW_PERIOD = 14 
EXTENSION_PERIOD = 14  

STAFF_FILE = "staff.csv"
BORROWERS_FILE = "borrowers.csv"
BOOKS_FILE = "inventories.csv"
LOANS_FILE = "loaned.csv"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def read_csv_file(file_path):
    data = []
    try:
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                data.append(row)
        return data
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def write_csv_file(file_path, data, fieldnames):
    try:
        with open(file_path, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        return True
    except Exception as e:
        print(f"Error writing to file: {e}")
        return False

def login():
    staff_data = read_csv_file(STAFF_FILE)
    
    for attempt in range(LOGIN_ATTEMPTS):
        clear_screen()
        print("===== Library Management System =====")
        print("Login")
        print(f"Attempts remaining: {LOGIN_ATTEMPTS - attempt}")
        
        user_id = input("Enter UserID: ")
        password = input("Enter Password: ")
        
        for staff in staff_data:
            if staff["UserID"] == user_id and staff["Password"] == password:
                if staff["Status"].lower() == "active":
                    return staff
                else:
                    print(f"Your account is {staff['Status']}. Please contact an administrator.")
                    input("Press Enter to continue...")
                    return None
        
        print("Invalid UserID or Password. Please try again.")
        input("Press Enter to continue...")
    
    print("Maximum login attempts reached. Your account has been blocked.")
    input("Press Enter to continue...")
    return None

def librarian_menu(staff):
    while True:
        clear_screen()
        print(f"===== Library Management System - Librarian: {staff['Name']} =====")
        print("1. Manage Borrowing Books")
        print("2. Search and View Books")
        print("0. Logout")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            manage_borrowing_books()
        elif choice == "2":
            search_and_view_books()
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")

def supervisor_menu(staff):
    while True:
        clear_screen()
        print(f"===== Library Management System - Supervisor: {staff['Name']} =====")
        print("1. Manage Book Inventories")
        print("2. Manage Accounts")
        print("3. Search and View Books")
        print("0. Logout")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            manage_book_inventories()
        elif choice == "2":
            manage_accounts()
        elif choice == "3":
            search_and_view_books()
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")

def manage_borrowing_books():
    while True:
        clear_screen()
        print("===== Manage Borrowing Books =====")
        print("1. Loan Books")
        print("2. Return Books")
        print("3. Extend Loan Period")
        print("0. Back to Main Menu")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            loan_books()
        elif choice == "2":
            return_books()
        elif choice == "3":
            extend_loan_period()
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")

def loan_books():
    clear_screen()
    print("===== Loan Books =====")
    
    borrower_id = input("Enter Borrower ID: ")
    borrowers = read_csv_file(BORROWERS_FILE)
    
    borrower_found = False
    for borrower in borrowers:
        if borrower["BorrowerID"] == borrower_id:
            borrower_found = True
            print(f"Borrower: {borrower['Name']}")
            break
    
    if not borrower_found:
        print(f"Borrower with ID {borrower_id} not found.")
        input("Press Enter to continue...")
        return
    
    book_id = input("Enter Book ID: ")
    books = read_csv_file(BOOKS_FILE)
    
    book_found = False
    for book in books:
        if book["BookID"] == book_id:
            book_found = True
            if int(book["CopiesAvailable"]) > 0:
                due_date = (datetime.now() + timedelta(days=BORROW_PERIOD)).strftime("%d/%m/%Y")
                
                book["CopiesAvailable"] = str(int(book["CopiesAvailable"]) - 1)
                book["OnLoan"] = str(int(book["OnLoan"]) + 1)
                
                loans = read_csv_file(LOANS_FILE)
                new_loan = {
                    "BookID": book_id,
                    "BorrowerID": borrower_id,
                    "Due": due_date
                }
                loans.append(new_loan)
                
                if write_csv_file(BOOKS_FILE, books, books[0].keys()) and \
                   write_csv_file(LOANS_FILE, loans, loans[0].keys()):
                    print(f"Book '{book['Title']}' has been loaned to {borrower['Name']}.")
                    print(f"Due date: {due_date}")
                else:
                    print("Error occurred while updating records.")
            else:
                print(f"Book '{book['Title']}' is not available for loan.")
            break
    
    if not book_found:
        print(f"Book with ID {book_id} not found.")
    
    input("Press Enter to continue...")

def return_books():
    clear_screen()
    print("===== Return Books =====")
    
    book_id = input("Enter Book ID: ")
    
    loans = read_csv_file(LOANS_FILE)
    book_on_loan = False
    loan_index = -1
    
    for i, loan in enumerate(loans):
        if loan["BookID"] == book_id:
            book_on_loan = True
            loan_index = i
            break
    
    if not book_on_loan:
        print(f"Book with ID {book_id} is not currently on loan.")
        input("Press Enter to continue...")
        return
    
    books = read_csv_file(BOOKS_FILE)
    for book in books:
        if book["BookID"] == book_id:
            book["CopiesAvailable"] = str(int(book["CopiesAvailable"]) + 1)
            book["OnLoan"] = str(int(book["OnLoan"]) - 1)
            break
    
    borrower_id = loans[loan_index]["BorrowerID"]
    loans.pop(loan_index)
    
    if write_csv_file(BOOKS_FILE, books, books[0].keys()) and \
       write_csv_file(LOANS_FILE, loans, loans[0].keys()):
        print(f"Book with ID {book_id} has been returned successfully.")
    else:
        print("Error occurred while updating records.")
    
    input("Press Enter to continue...")

def extend_loan_period():
    """Handle extending the loan period"""
    clear_screen()
    print("===== Extend Loan Period =====")
    
    book_id = input("Enter Book ID: ")
    
    loans = read_csv_file(LOANS_FILE)
    book_on_loan = False
    
    for loan in loans:
        if loan["BookID"] == book_id:
            book_on_loan = True
            
            current_due = datetime.strptime(loan["Due"], "%d/%m/%Y")
            
            new_due = (current_due + timedelta(days=EXTENSION_PERIOD)).strftime("%d/%m/%Y")
            
            loan["Due"] = new_due
            
            if write_csv_file(LOANS_FILE, loans, loans[0].keys()):
                print(f"Loan period for Book ID {book_id} has been extended.")
                print(f"New due date: {new_due}")
            else:
                print("Error occurred while updating records.")
            
            break
    
    if not book_on_loan:
        print(f"Book with ID {book_id} is not currently on loan.")
    
    input("Press Enter to continue...")

def search_and_view_books():
    clear_screen()
    print("===== Search and View Books =====")
    print("1. Search by Book ID")
    print("2. Search by Book Title")
    print("0. Back")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        search_by_book_id()
    elif choice == "2":
        search_by_book_title()
    elif choice == "0":
        return
    else:
        print("Invalid choice. Please try again.")
        input("Press Enter to continue...")
        search_and_view_books()

def search_by_book_id():
    clear_screen()
    print("===== Search by Book ID =====")
    
    book_id = input("Enter Book ID: ")
    books = read_csv_file(BOOKS_FILE)
    
    book_found = False
    for book in books:
        if book["BookID"] == book_id:
            book_found = True
            display_book_info(book)
            break
    
    if not book_found:
        print(f"Book with ID {book_id} not found.")
    
    input("Press Enter to continue...")

def search_by_book_title():
    clear_screen()
    print("===== Search by Book Title =====")
    
    title = input("Enter Book Title: ").lower()
    books = read_csv_file(BOOKS_FILE)
    
    matching_books = []
    for book in books:
        if title in book["Title"].lower():
            matching_books.append(book)
    
    if matching_books:
        print(f"Found {len(matching_books)} matching books:")
        for i, book in enumerate(matching_books, 1):
            print(f"\n--- Book {i} ---")
            display_book_info(book)
    else:
        print(f"No books found with title containing '{title}'.")
    
    input("Press Enter to continue...")

def display_book_info(book):
    print(f"Book ID: {book['BookID']}")
    print(f"Title: {book['Title']}")
    print(f"Author: {book['Author']}")
    print(f"Genre: {book['Genre']}")
    print(f"Published Year: {book['PublishedYear']}")
    print(f"Total Copies: {book['TotalCopies']}")
    print(f"Copies Available: {book['CopiesAvailable']}")
    print(f"On Loan: {book['OnLoan']}")
    print(f"Deleted: {book['Deleted']}")

def manage_book_inventories():
    while True:
        clear_screen()
        print("===== Manage Book Inventories =====")
        print("1. Add New Books")
        print("2. Update Book Status")
        print("0. Back to Main Menu")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            add_new_book()
        elif choice == "2":
            update_book_status()
        elif choice == "0":
            return
        else:
            print("Invalid choice. Please try again.")
            input("Press Enter to continue...")

def add_new_book():
    clear_screen()
    print("===== Add New Book =====")
    
    books = read_csv_file(BOOKS_FILE)
    
    max_id = 0
    for book in books:
        book_id = int(book["BookID"])
        if book_id > max_id:
            max_id = book_id
    
    new_book_id = str(max_id + 1)
    
    title = input("Enter Book Title: ")
    author = input("Enter Author: ")
    genre = input("Enter Genre: ")
    year = input("Enter Published Year: ")
    
    while not year.isdigit():
        print("Year must be a number.")
        year = input("Enter Published Year: ")
    
    total_copies = input("Enter Total Copies: ")
    
    while not total_copies.isdigit():
        print("Total Copies must be a number.")
        total_copies = input("Enter Total Copies: ")
    
    new_book = {
        "BookID": new_book_id,
        "Title": title,
        "Author": author,
        "Genre": genre,
        "PublishedYear": year,
        "TotalCopies": total_copies,
        "CopiesAvailable": total_copies,  # All copies available initially
        "OnLoan": "0",                   # None on loan initially
        "Deleted": "0"                   # Not deleted
    }
    
    books.append(new_book)
    
    if write_csv_file(BOOKS_FILE, books, books[0].keys()):
        print(f"Book '{title}' has been added successfully with ID {new_book_id}.")
    else:
        print("Error occurred while adding the book.")
    
    input("Press Enter to continue...")

def update_book_status():
    clear_screen()
    print("===== Update Book Status =====")
    
    book_id = input("Enter Book ID: ")
    books = read_csv_file(BOOKS_FILE)
    
    book_found = False
    for book in books:
        if book["BookID"] == book_id:
            book_found = True
            
            print(f"Book: {book['Title']}")
            print("Current Status:")
            
            if book["Deleted"] == "1":
                print("Deleted")
            elif int(book["OnLoan"]) > 0:
                print("On Loan")
            else:
                print("Available")
            
            print("\nSelect new status:")
            print("1. Available")
            print("2. On Loan")
            print("3. Deleted")
            
            status_choice = input("Enter your choice: ")
            
            if status_choice == "1":
                if book["Deleted"] == "1":
                    book["Deleted"] = "0"
                    print("Book status updated to Available.")
                else:
                    print("Book is already Available.")
            elif status_choice == "3":
                book["Deleted"] = "1"
                print("Book status updated to Deleted.")
            else:
                print("Invalid choice or operation not permitted.")
            
            if write_csv_file(BOOKS_FILE, books, books[0].keys()):
                print("Book status updated successfully.")
            else:
                print("Error occurred while updating book status.")
            
            break
    
    if not book_found:
        print(f"Book with ID {book_id} not found.")
    
    input("Press Enter to continue...")

def manage_accounts():
    clear_screen()
    print("===== Manage Accounts =====")
    
    staff_data = read_csv_file(STAFF_FILE)
    
    print("Non-active accounts:")
    non_active_accounts = []
    
    for i, staff in enumerate(staff_data):
        if staff["Status"].lower() != "active":
            non_active_accounts.append((i, staff))
            print(f"{len(non_active_accounts)}. UserID: {staff['UserID']}, Name: {staff['Name']}, Role: {staff['Role']}, Status: {staff['Status']}")
    
    if not non_active_accounts:
        print("No non-active accounts found.")
        input("Press Enter to continue...")
        return
    
    choice = input("\nEnter the number of the account to activate (0 to cancel): ")
    
    if choice == "0":
        return
    
    try:
        choice_index = int(choice) - 1
        if 0 <= choice_index < len(non_active_accounts):
            staff_index, staff = non_active_accounts[choice_index]
            
            staff_data[staff_index]["Status"] = "active"
            
            if write_csv_file(STAFF_FILE, staff_data, staff_data[0].keys()):
                print(f"Account for {staff['Name']} has been activated successfully.")
            else:
                print("Error occurred while updating account status.")
        else:
            print("Invalid choice.")
    except ValueError:
        print("Please enter a valid number.")
    
    input("Press Enter to continue...")

def main():
    while True:
        staff = login()
        
        if staff:
            if staff["Role"].lower() == "librarian":
                librarian_menu(staff)
            elif staff["Role"].lower() == "supervisor":
                supervisor_menu(staff)
            else:
                print(f"Unknown role: {staff['Role']}")
                input("Press Enter to continue...")
        else:
            retry = input("Do you want to try again? (y/n): ")
            if retry.lower() != 'y':
                break

if __name__ == "__main__":
    main() 