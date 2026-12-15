# Manage Books (Add, View, Update, Delete)

import csv
import sys
main = sys.modules['__main__']

""""REUSEABLE FUNCTIONS"""
# ----- Binary Search -----
def binary_search_by_title(sorted_data, target):
    low = 0
    high = len(sorted_data) - 1
    target = target.strip().casefold()

    while low <= high:
        mid = (low + high) // 2
        # Title is at index 1
        mid_title = sorted_data[mid][1].strip().casefold()

        if mid_title == target:
            # Find the first matching title
            while mid > 0 and sorted_data[mid - 1][1].strip().casefold() == target:
                mid -= 1

            # Collect all books with the same title
            matches = []
            while mid < len(sorted_data) and sorted_data[mid][1].strip().casefold() == target:
                matches.append(sorted_data[mid])
                mid += 1

            return matches

        elif mid_title < target:
            low = mid + 1
        else:
            high = mid - 1

    return []

# Check whether the ISBN exists in the CSV file
def check_isbn(isbn):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()

    csv_not_empty = "not_empty" #True

    if len(lines) == 2 and (lines[1] == "\n" or lines[1] == "\r\n"): # Windows might create it as \r\n
        csv_not_empty = "empty" #False
        book_csv.close()
        return csv_not_empty
    
    if csv_not_empty == "not_empty":
        # Check duplicated ISBN
        for i in lines:
            if i == "\n" or i == "\r\n":
                continue

            separate = next(csv.reader([i]))

            isbn_exist = separate[3]
            
            if isbn_exist == isbn:
                book_csv.close()
                return True
        else:
            book_csv.close()
            return False

# Check whether the CopyID exists in the CSV file
def check_copyID(copy_id):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()

    csv_not_empty = "not_empty"

    if len(lines) == 2 and (lines[1] == "\n" or lines[1] == "\r\n"):
        csv_not_empty = "empty"
        book_csv.close()
        return csv_not_empty

    if csv_not_empty == "not_empty":
        for i in lines:
            if i == "\n" or i == "\r\n":
                continue

            separate = next(csv.reader([i]))
            id_exist = separate[0]

            if id_exist == copy_id:
                book_csv.close()
                return True
        else:
            book_csv.close()
            return False

# Function: Change ISBN-10 to ISBN-13
def isbn10_13(isbn10):
    isbn10 = isbn10.replace("-", "").replace(" ", "").upper()

    if len(isbn10) != 10:
        raise ValueError("ISBN-10 must contain exactly 10 characters.")

    for i in range(0, 9):
        if isbn10[i] not in "0123456789":
            raise ValueError("The first 9 ISBN-10 characters must be digits.")

    if isbn10[9] not in "0123456789X":
        raise ValueError("The ISBN-10 check character must be a digit or X.")

    total = 0
    for i in range(0, 9):
        total = total + int(isbn10[i]) * (10 - i)

    if isbn10[9] == "X":
        check_value = 10
    else:
        check_value = int(isbn10[9])

    total = total + check_value

    if total % 11 != 0:
        raise ValueError("Invalid ISBN-10 check digit.")

    first_twelve = "978" + isbn10[:9]
    total = 0
    for i in range(0, 12):
        if i % 2 == 0:
            total = total + int(first_twelve[i])
        else:
            total = total + int(first_twelve[i]) * 3

    check_digit = (10 - total % 10) % 10
    return first_twelve + str(check_digit)

def title_check():

    attempt = 0
    while True:
        title = input("- Book Title: ").strip()
        if title == "":
            print("[ERROR]: Book title must not be left empty.")
            attempt += 1
        elif "," in title or "\n" in title or "\r" in title:
            print("[ERROR]: Book title must not contain commas or line breaks.")
            attempt += 1
        else:
            return title

        if attempt == 5:
            main.human_verification()
            attempt = 0

def author_check():

    attempt = 0
    while True:
        num_authors = input("- Number of Authors: ").strip()
        if num_authors == "" or not num_authors.isdigit() or int(num_authors) < 1:
            print("[ERROR]: Enter a whole number of at least 1 author.")
            attempt += 1
        else:
            break
        if attempt == 5:
            main.human_verification()
            attempt = 0

    authors = []
    for i in range(int(num_authors)):
        while True:
            author_name = input(f"- Author {i+1}: ").strip()
            if author_name == "":
                print("[ERROR]: Author name must not be left empty.")
            elif "," in author_name or ";" in author_name or "\n" in author_name or "\r" in author_name:
                print("[ERROR]: Author name must not contain commas, semicolons or line breaks.")
            else:
                authors.append(author_name)
                break
    return "; ".join(authors)

def isbn_check():

    attempt = 0
    while True:
        isbn = input("- ISBN: ").strip().replace("-", "").replace(" ", "").upper()

        if isbn == "":
            print("[ERROR]: ISBN must not be left empty.")
            attempt += 1
        elif len(isbn) == 10:
            try:
                isbn = isbn10_13(isbn)
                return isbn
            except ValueError as error:
                print(f"[ERROR]: {error}")
                attempt += 1
        elif len(isbn) == 13 and isbn.isdigit():
            total = 0
            for i in range(0, 12):
                if i % 2 == 0:
                    total = total + int(isbn[i])
                else:
                    total = total + int(isbn[i]) * 3
            expected_check = (10 - total % 10) % 10

            if expected_check == int(isbn[12]):
                return isbn
            print("[ERROR]: Invalid ISBN-13 check digit.")
            attempt += 1
        else:
            print("[ERROR]: ISBN must contain 10 valid ISBN-10 characters or 13 digits.")
            attempt += 1

        if attempt == 5:
            main.human_verification()
            attempt = 0

def year_check():

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        year = input("- Publisher Year: ").strip()

        if year == "":
            has_invalid = True
            print("[ERROR]: Publisher Year must not be left empty.")
            attempt += 1
        elif len(year) != 4:
            has_invalid = True
            print("[ERROR]: Publisher Year must be exactly 4 digits.")
            attempt += 1
        else:
            for ch in year:
                if ch not in "0123456789":
                    has_invalid = True
                    print("[ERROR]: Publisher Year must contain numbers only.")
                    attempt += 1
                    break

            if has_invalid == False:
                year_num = int(year)
                if year_num < 1000 or year_num > 2100:
                    has_invalid = True
                    print("[ERROR]: Publisher Year must be between 1000 and 2100.")
                    attempt += 1

        if attempt == 5:
            main.human_verification()
            attempt = 0

    return year

# Function: Checking Publisher
def publisher_check():

    attempt = 0
    while True:
        publisher = input("- Publisher: ").strip()
        if publisher == "":
            print("[ERROR]: Publisher must not be left empty.")
            attempt += 1
        elif "," in publisher or "\n" in publisher or "\r" in publisher:
            print("[ERROR]: Publisher must not contain commas or line breaks.")
            attempt += 1
        else:
            return publisher
        if attempt == 5:
            main.human_verification()
            attempt = 0

def genre_check():

    attempt = 0
    while True:
        genre = input("- Genre: ").strip()
        if genre == "":
            print("[ERROR]: Genre must not be left empty.")
            attempt += 1
        elif "," in genre or "\n" in genre or "\r" in genre:
            print("[ERROR]: Genre must not contain commas or line breaks.")
            attempt += 1
        else:
            return genre.title()
        if attempt == 5:
            main.human_verification()
            attempt = 0

def language_check():

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        language = input("- Language: ").strip()

        for ch in language:
            if ch in "0123456789!@#$%^&*()_+-=[]{}|;:',.<>?/~`" + '"':
                has_invalid = True
                print("[ERROR]: Language must not contain numbers or symbols.")
                attempt += 1
                break

        if language == "":
            has_invalid = True
            print("[ERROR]: Language must not be left empty.")
            attempt += 1

        if attempt == 5:
            main.human_verification()
            attempt = 0

    return language.title()

# Function: Checking Quantity
def quantity_check():

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        quantity = input("- Quantity: ").strip()

        if quantity == "":
            has_invalid = True
            print("[ERROR]: Quantity must not be left empty.")
            attempt += 1
        else:
            for ch in quantity:
                if ch not in "0123456789":
                    has_invalid = True
                    print("[ERROR]: Quantity must contain numbers only.")
                    attempt += 1
                    break

        if attempt == 5:
            main.human_verification()
            attempt = 0

    return int(quantity)

# Function: Display book details
def printBookDetails(terminal_width, num, var):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()

    found = False

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        if lines[i].startswith("CopyID"):
            continue

        columns = next(csv.reader([lines[i]]))

        if columns[num].lower() == var.lower():
            copy_id = columns[0]
            title = columns[1]
            author = columns[2]
            isbn = columns[3]
            publisher = columns[4]
            year = columns[5]
            genre = columns[6]
            language = columns[7]
            status = columns[8]
            quantity = columns[9]

            print("-"*terminal_width)
            print("Book Search Results:")
            print("-"*terminal_width)
            print(f"- CopyID: {copy_id}")
            print(f"- Title: {title}")
            print(f"- Author: {author}")
            print(f"- ISBN: {isbn}")
            print(f"- Publisher: {publisher}")
            print(f"- Publisher Year: {year}")
            print(f"- Genre: {genre}")
            print(f"- Language: {language}")
            print(f"- Status: {status}")
            print(f"- Quantity: {quantity}")
            print("-"*terminal_width)

            found = True
            break

    book_csv.close()

    if found == False:
        print("[ERROR]: Book not found in system.")
        print("Returning back to Manage Books menu...\n\n")

# Function: Display all books matching a genre
def printBooksByGenre(terminal_width, var):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    count = 0

    print("-"*terminal_width)
    print(f"Books with Genre '{var}':")
    print("-"*terminal_width)

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        if lines[i].startswith("CopyID"):
            continue

        columns = next(csv.reader([lines[i]]))

        if len(columns) >= 10 and columns[6].lower() == var.lower():
            count += 1

            print(f"- CopyID: {columns[0]}")
            print(f"- Title: {columns[1]}")
            print(f"- Author: {columns[2]}")
            print(f"- ISBN: {columns[3]}")
            print(f"- Publisher: {columns[4]}")
            print(f"- Publisher Year: {columns[5]}")
            print(f"- Genre: {columns[6]}")
            print(f"- Language: {columns[7]}")
            print(f"- Status: {columns[8]}")
            print(f"- Quantity: {columns[9]}")
            print("-"*terminal_width)

    if count == 0:
        print("[ERROR]: No books found with that genre.")
        print("Returning back to Manage Books menu...\n\n")
    else:
        print(f"[INFO]: {count} book(s) found.")
        print("-"*terminal_width)
        
# Function: Display all books
def printAllBooks(terminal_width):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    count = 0

    print("-"*terminal_width)
    print("All Books in Library:")
    print("-"*terminal_width)

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("CopyID"):
            continue

        columns = next(csv.reader([i]))

        if len(columns) >= 10:
            count += 1
            print(f"- {columns[0]} | {columns[1]} | {columns[2]} | {columns[6]} | {columns[8]} | {columns[9]}")
            print("-"*terminal_width)

    if count == 0:
        print("[INFO]: No books found in the library.")
        print("-"*terminal_width)

# Function: Get current quantity of a book
def get_book_quantity(copy_id):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        separate = next(csv.reader([lines[i]]))

        if len(separate) >= 10 and separate[0] == copy_id:
            return int(separate[9])

    return 0

# Function: Update a specific field for a book
def update_book_field(copy_id, field, new_value):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    updated = False

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        separate = next(csv.reader([lines[i]]))

        if len(separate) >= 10 and separate[0] == copy_id:
            if field == "Title":
                separate[1] = new_value
            elif field == "Author":
                separate[2] = new_value
            elif field == "Publisher":
                separate[4] = new_value
            elif field == "Publisher Year":
                separate[5] = new_value
            elif field == "Genre":
                separate[6] = new_value
            elif field == "Language":
                separate[7] = new_value
            elif field == "Quantity":
                separate[9] = new_value

            lines[i] = ",".join(separate) + "\n"
            updated = True
            break

    if updated == True:
        book_csv = open("books.csv", "w")
        book_csv.writelines(lines)
        book_csv.close()
        return True
    else:
        return False

# Function: Add a New Book
def option1(terminal_width):
    from time import sleep

    print("Please enter the following book details: ")

    title = title_check()
    author = author_check()
    isbn = isbn_check()

    isbn_status = check_isbn(isbn)

    if isbn_status == True:
        print(f"[ERROR]: ISBN '{isbn}' already exists in the system.")
        input("\nPress Enter to return to the Manage Books menu...")
        return
    
    publisher = publisher_check()
    year = year_check()
    genre = genre_check()
    language = language_check()
    quantity = quantity_check()

    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    last_copy_num = 1000

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        separate = next(csv.reader([i]))
        if len(separate) >= 1 and separate[0].isdigit():
            num_part = int(separate[0])
            if num_part > last_copy_num:
                last_copy_num = num_part

    loan_csv = open("loans.csv", "r")
    loan_lines = loan_csv.readlines()
    loan_csv.close()

    for i in loan_lines:
        if i == "\n" or i == "\r\n" or i.startswith("LoanId"):
            continue
        separate = next(csv.reader([i]))
        if len(separate) >= 3 and separate[2].isdigit():
            num_part = int(separate[2])
            if num_part > last_copy_num:
                last_copy_num = num_part

    next_copy_num = last_copy_num + 1
    status = "Available"

    print("-"*terminal_width)
    print("\nPlease confirm the following details: ")
    print(f"- Title: {title}")
    print(f"- Author: {author}")
    print(f"- ISBN: {isbn}")
    print(f"- Publisher: {publisher}")
    print(f"- Publisher Year: {year}")
    print(f"- Genre: {genre}")
    print(f"- Language: {language}")
    print(f"- Quantity: {quantity}")
    confirm = input("\nDo you want to add this book? (y/n) ").lower()

    if confirm in ("y", "yes"):
        copy_id = str(next_copy_num)
        book_csv = open("books.csv", "a")
        book_csv.write(f"{copy_id},{title},{author},{isbn},{publisher},{year},{genre},{language},{status},{quantity}\n")
        book_csv.close()

        if quantity == 1:
            print(f"\n[INFO]: Book '{title}' added successfully with 1 copy.")
        else:
            print(f"\n[INFO]: Book '{title}' added successfully with {quantity} copies.")

        input("\nPress Enter to return to the Manage Books menu...")
    else:
        print("\n[INFO]: Book addition cancelled.")
        input("\nPress Enter to return to the Manage Books menu...")

# Function: View Book Details
def option2(terminal_width):

    from time import sleep

    options = """
    [1] Search by CopyID
    [2] Search by ISBN
    [3] Search by Title
    [4] Search by Genre
    [5] View All Books
    [0] Back to Manage Books Menu
    """

    print("\nView Book Details")
    print("-"*terminal_width)
    print(options)
    print("-"*terminal_width)

    choice_opt1 = "0-5"
    choice_opt2 = {"0", "1", "2", "3", "4", "5"}
    choice_opt3 = "0 and 5"

    user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

    if user_choice == "0":
        print("\nReturning back to Manage Books menu...\n\n")
        print("="*terminal_width)
        sleep(0.5)
        return

    elif user_choice == "1":
        print("\n" + "="*terminal_width)
        search_value = input("- CopyID: ").strip()
        printBookDetails(terminal_width, 0, search_value)
        input("\nPress Enter to return to the Manage Books menu...")

    elif user_choice == "2":
        print("\n" + "="*terminal_width)

        attempt = 0

        while True:
            search_value = input("- ISBN: ").strip().replace("-", "").replace(" ", "").upper()
            valid = False

            if len(search_value) == 10:
                try:
                    search_value = isbn10_13(search_value)
                    valid = True
                except ValueError as error:
                    print(f"[ERROR]: {error}")

            elif len(search_value) == 13 and search_value.isdigit():
                total = 0
                for i in range(0, 12):
                    total = total + int(search_value[i]) * (1 if i % 2 == 0 else 3)

                if (10 - total % 10) % 10 == int(search_value[12]):
                    valid = True
                else:
                    print("[ERROR]: Invalid ISBN-13 check digit.")

            else:
                print("[ERROR]: Enter a valid ISBN-10 or ISBN-13.")

            if valid:
                break

            attempt += 1
            if attempt == 5:
                main.human_verification()
                attempt = 0

        printBookDetails(terminal_width, 3, search_value)
        input("\nPress Enter to return to the Manage Books menu...")

    elif user_choice == "3":
        print("\n" + "="*terminal_width)
        search_value = input("- Book Title: ").strip()
        
        # Load all books into a list
        book_csv = open("books.csv", "r")
        lines = book_csv.readlines()
        book_csv.close()
        
        all_books = []
        for i in lines:
            if i == "\n" or i == "\r\n":
                continue
            if i.startswith("CopyID"):
                continue
            all_books.append(next(csv.reader([i])))
        
        # Sort by Title using Merge Sort (import from reports_module)
        from reports_module import merge_sort
        sorted_books = merge_sort(all_books, 1, True)
        
        # Binary Search
        found_books = binary_search_by_title(sorted_books, search_value)

        if found_books:
            print("-"*terminal_width)
            print(f"Book Search Results: {len(found_books)} matching record(s) found.")
            print("-"*terminal_width)

            for found_book in found_books:
                print(f"- CopyID: {found_book[0]}")
                print(f"- Title: {found_book[1]}")
                print(f"- Author: {found_book[2]}")
                print(f"- ISBN: {found_book[3]}")
                print(f"- Publisher: {found_book[4]}")
                print(f"- Publisher Year: {found_book[5]}")
                print(f"- Genre: {found_book[6]}")
                print(f"- Language: {found_book[7]}")
                print(f"- Status: {found_book[8]}")
                print(f"- Quantity: {found_book[9]}")
                print("-"*terminal_width)

        else:
            print("[ERROR]: Book not found in system.")
            print("Returning back to Manage Books menu...\n\n")
        
        input("\nPress Enter to return to the Manage Books menu...")

    elif user_choice == "4":
        print("\n" + "="*terminal_width)

        attempt = 0

        while True:
            search_value = input("- Genre: ").strip()

            if search_value != "" and "," not in search_value and "\n" not in search_value and "\r" not in search_value:
                break

            print("[ERROR]: Genre must not be empty or contain commas or line breaks.")
            attempt += 1

            if attempt == 5:
                main.human_verification()
                attempt = 0

        printBooksByGenre(terminal_width, search_value)
        input("\nPress Enter to return to the Manage Books menu...")

    elif user_choice == "5":
        print("\n" + "="*terminal_width)
        printAllBooks(terminal_width)
        input("\nPress Enter to return to the Manage Books menu...")

# Function: Update Book Information
def option3(terminal_width):

    from time import sleep

    print("Please enter the CopyID to begin updating:")
    copy_id = input("- CopyID: ").strip()

    copy_status = check_copyID(copy_id)

    if copy_status == True:
        printBookDetails(terminal_width, 0, copy_id)

        options = """
        [1] Title
        [2] Author
        [3] Publisher
        [4] Publisher Year
        [5] Genre
        [6] Language
        [7] Quantity
        [0] Cancel and Back to Manage Books Menu
        """

        print("\nSelect the field you want to update:")
        print("-"*terminal_width)
        print(options)
        print("-"*terminal_width)

        choice_opt1 = "0-7"
        choice_opt2 = {"0", "1", "2", "3", "4", "5", "6", "7"}
        choice_opt3 = "0 and 7"

        user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

        if user_choice == "0":
            print("\n[INFO]: Update cancelled.")
            input("\nPress Enter to return to the Manage Books menu...")
            return

        elif user_choice == "1":
            new_value = title_check()
            field = "Title"
        elif user_choice == "2":
            new_value = author_check()
            field = "Author"
        elif user_choice == "3":
            new_value = publisher_check()
            field = "Publisher"
        elif user_choice == "4":
            new_value = year_check()
            field = "Publisher Year"
        elif user_choice == "5":
            new_value = genre_check()
            field = "Genre"
        elif user_choice == "6":
            new_value = language_check()
            field = "Language"
        elif user_choice == "7":
            current_qty = get_book_quantity(copy_id)

            has_invalid = True
            attempt = 0

            while has_invalid:
                has_invalid = False

                print(f"\nCurrent Quantity: {current_qty}")
                change = input("- Enter quantity change (e.g. +3 or -3): ").strip()

                if change == "":
                    has_invalid = True
                    print("[ERROR]: Quantity change must not be left empty.")
                    attempt += 1
                else:
                    operator = change[0]
                    amount_str = change[1:]

                    if operator not in ("+", "-") or amount_str.isdigit() == False:
                        has_invalid = True
                        print("[ERROR]: Invalid input. Please enter + or - followed by a number.")
                        attempt += 1
                    else:
                        amount = int(amount_str)

                        if operator == "+":
                            new_quantity = current_qty + amount
                        elif operator == "-":
                            new_quantity = current_qty - amount

                        if new_quantity < 0:
                            has_invalid = True
                            print("[ERROR]: Quantity cannot be less than 0.")
                            attempt += 1

                if attempt == 5:
                    main.human_verification()
                    attempt = 0

            new_value = str(new_quantity)
            field = "Quantity"

        update_status = update_book_field(copy_id, field, new_value)

        if update_status == True:
            print(f"\n[INFO]: CopyID '{copy_id}' {field.lower()} updated successfully.")
            input("\nPress Enter to return to the Manage Books menu...")
            return
        else:
            print("\n[ERROR]: Update failed. Please try again.")
            input("\nPress Enter to return to the Manage Books menu...")
            return

    else:
        print("[ERROR]: No book with that CopyID was found.")
        input("\nPress Enter to return to the Manage Books menu...")
        return

# Function: Delete a Book
def option4(terminal_width):
    print("Please enter the CopyID to delete:")
    copy_id = input("- CopyID: ").strip()

    copy_status = check_copyID(copy_id)

    if copy_status == True:
        printBookDetails(terminal_width, 0, copy_id)

        # Check whether this book is currently on loan
        loan_csv = open("loans.csv", "r")
        loan_lines = loan_csv.readlines()
        loan_csv.close()

        has_active_loan = False

        for i in loan_lines:
            if i == "\n" or i == "\r\n":
                continue
            if i.startswith("LoanId"):
                continue

            separate = next(csv.reader([i]))
            if len(separate) >= 7 and separate[2] == copy_id and separate[5] == "":
                has_active_loan = True
                break

        if has_active_loan == True:
            print("[ERROR]: Cannot delete this book because it is currently on loan.")
            print("Please wait until the book is returned before deleting it.")
            input("\nPress Enter to return to the Manage Books menu...")
            return

        confirm = input("Are you sure you want to delete this book? (y/n) ").lower()

        if confirm in ("y", "yes"):
            book_csv = open("books.csv", "r")
            lines = book_csv.readlines()
            book_csv.close()

            deleted = False

            for i in range(0, len(lines)):
                if lines[i] == "\n" or lines[i] == "\r\n":
                    continue

                separate = next(csv.reader([lines[i]]))

                if len(separate) >= 10 and separate[0] == copy_id:
                    lines[i] = ""
                    deleted = True
                    break

            if deleted == True:
                book_csv = open("books.csv", "w")
                for i in lines:
                    if i != "":
                        book_csv.write(i)
                book_csv.close()

                print(f"\n[INFO]: Book with CopyID '{copy_id}' deleted successfully.")
                input("\nPress Enter to return to the Manage Books menu...")
                return
            else:
                print("\n[ERROR]: Delete failed. Please try again.")
                input("\nPress Enter to return to the Manage Books menu...")
                return
        else:
            print("\n[INFO]: Deletion cancelled.")
            input("\nPress Enter to return to the Manage Books menu...")
            return
    else:
        print("[ERROR]: No book with that CopyID was found.")
        input("\nPress Enter to return to the Manage Books menu...")
        return

# Function: Selection for user
def book_selection(terminal_width):

    from time import sleep
    
    while True:
        options = """
        [1] Add a New Book
        [2] View Book Details
        [3] Update Book Information
        [4] Delete a Book
        [0] Back to Main Menu
        """
        
        print("\n"*10)
        print("\n\n" + "="*terminal_width)
        print("\n" + "MANAGE BOOKS".center(terminal_width) + "\n")
        print("="*terminal_width)

        print(options)

        print("-"*terminal_width)

        choice_opt1 = "0-4"
        choice_opt2 = {"0", "1", "2", "3", "4"}
        choice_opt3 = "0 and 4"

        user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

        if user_choice == "0":
            print("\nReturning back to Main Menu...\n\n")
            print("="*terminal_width)
            sleep(0.5)
            return
        elif user_choice == "1":
            print("\n" + "="*terminal_width + "\n")
            option1(terminal_width)
        elif user_choice == "2":
            print("\n" + "="*terminal_width + "\n")
            option2(terminal_width)   
        elif user_choice == "3":
            print("\n" + "="*terminal_width + "\n")
            option3(terminal_width)   
        else:
            print("\n" + "="*terminal_width + "\n")
            option4(terminal_width)