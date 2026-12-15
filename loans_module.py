# Process a Loan Checkout & Return

import csv
import sys
main = sys.modules['__main__']

""""REUSEABLE FUNCTIONS"""
# Check whether a book CopyID exists and is available
def check_copyID_available(copy_id):
    with open("books.csv", "r", newline="") as book_csv:
        lines = book_csv.readlines()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("CopyID"):
            continue

        separate = next(csv.reader([i]))
        if len(separate) >= 10 and separate[0] == copy_id:
            if int(separate[9]) > 0:
                return True
            else:
                return False
    return "not_found"

# Check whether a member exists
def check_memberID_loans(member_id):
    with open("members.csv", "r", newline="") as member_csv:
        lines = member_csv.readlines()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("MemberID"):
            continue

        separate = next(csv.reader([i]))
        if len(separate) >= 4 and separate[0] == member_id:
            return True
    return False

# Get current active loans for a member
def get_member_active_loans(member_id):
    with open("members.csv", "r", newline="") as member_csv:
        lines = member_csv.readlines()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("MemberID"):
            continue

        separate = next(csv.reader([i]))
        if len(separate) >= 4 and separate[0] == member_id:
            return int(separate[3])
    return 0

# Get book title by CopyID
def get_book_title_loans(copy_id):
    with open("books.csv", "r", newline="") as book_csv:
        lines = book_csv.readlines()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("CopyID"):
            continue

        separate = next(csv.reader([i]))
        if len(separate) >= 10 and separate[0] == copy_id:
            return separate[1]
    return "Unknown"

# Get member name by MemberID
def get_member_name_loans(member_id):
    with open("members.csv", "r", newline="") as member_csv:
        lines = member_csv.readlines()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("MemberID"):
            continue

        separate = next(csv.reader([i]))
        if len(separate) >= 4 and separate[0] == member_id:
            return separate[1]
    return "Unknown"

# Get next available LoanID
def get_next_loanID():
    with open("loans.csv", "r", newline="") as loan_csv:
        lines = loan_csv.readlines()

    last_num = 1000

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("LoanId"):
            continue

        separate = next(csv.reader([i]))
        if len(separate) >= 1 and separate[0].startswith("L"):
            num_part = separate[0].replace("L", "")
            if num_part.isdigit():
                num = int(num_part)
                if num > last_num:
                    last_num = num

    return f"L{last_num + 1}"

# Function: Checking number of books to borrow
def num_books_check():
    

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        num = input("- Number of books to borrow: ").strip()

        if num == "":
            has_invalid = True
            print("[ERROR]: Number of books must not be left empty.")
            attempt += 1
        else:
            is_digit = True
            for ch in num:
                if ch not in "0123456789":
                    is_digit = False
                    break

            if is_digit == False:
                has_invalid = True
                print("[ERROR]: Number of books must be a number.")
                attempt += 1
            elif int(num) < 1:
                has_invalid = True
                print("[ERROR]: Must borrow at least 1 book.")
                attempt += 1

        if attempt == 5:
            main.human_verification()
            attempt = 0

    return int(num)

# Function: Checking loan duration
def loan_duration_check():
    
    from time import sleep

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        duration = input("- Loan duration in days (press Enter for default 14): ").strip()

        if duration == "":
            return 14

        is_digit = True
        for ch in duration:
            if ch not in "0123456789":
                is_digit = False
                break

        if is_digit == False:
            has_invalid = True
            print("[ERROR]: Loan duration must be a number.")
            attempt += 1
        else:
            days = int(duration)
            if days < 1 or days > 21:
                has_invalid = True
                print("[ERROR]: Loan duration must be between 1 and 21 days.")
                attempt += 1

        if attempt == 5:
            main.human_verification()
            attempt = 0
            sleep(0.3)

    return days

# Function: Checking CopyID input for loans
def copyID_loan_check():
    

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        copy_id = input("- CopyID: ").strip()

        if copy_id == "":
            has_invalid = True
            print("[ERROR]: CopyID must not be left empty.")
            attempt += 1

        if attempt == 5:
            main.human_verification()
            attempt = 0

    return copy_id

# Function: Checking MemberID input for loans
def memberID_loan_check():
    attempt = 0
    while True:
        member_id = input("- Member ID: ").strip()
        if len(member_id) > 1 and member_id[0] == "M" and member_id[1:].isdigit() and int(member_id[1:]) > 0:
            return member_id
        print("[ERROR]: Enter a Member ID in the format M followed by a positive number.")
        attempt += 1
        if attempt == 5:
            main.human_verification()
            attempt = 0

def payment_check(fine_amount):
    attempt = 0
    while True:
        amount = input("- Amount paid by member: $").strip()
        valid = amount != ""

        if valid:
            if amount.count(".") > 1:
                valid = False
            elif "." in amount:
                parts = amount.split(".")
                if parts[0] == "" or not parts[0].isdigit() or parts[1] == "" or not parts[1].isdigit() or len(parts[1]) > 2:
                    valid = False
            elif not amount.isdigit():
                valid = False

        if not valid:
            print("[ERROR]: Enter a valid payment amount with no more than 2 decimal places.")
            attempt += 1
        else:
            amount_float = float(amount)
            if amount_float < fine_amount:
                print("[ERROR]: Amount paid must be equal to or more than the fine.")
                attempt += 1
            else:
                return amount_float

        if attempt == 5:
            main.human_verification()
            attempt = 0

def update_member_loan_count(member_id, change):
    with open("members.csv", "r", newline="") as member_csv:
        lines = member_csv.readlines()

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n" or lines[i].startswith("MemberID"):
            continue
        separate = next(csv.reader([lines[i]]))
        if len(separate) >= 4 and separate[0] == member_id:
            current_count = int(separate[3])
            new_count = current_count + change
            if new_count < 0:
                return False
            separate[3] = str(new_count)
            lines[i] = ",".join(separate) + "\n"
            member_csv = open("members.csv", "w")
            member_csv.writelines(lines)
            member_csv.close()
            return True
    return False

def update_book_quantity(copy_id, change):
    with open("books.csv", "r", newline="") as book_csv:
        lines = book_csv.readlines()

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n" or lines[i].startswith("CopyID"):
            continue
        separate = next(csv.reader([lines[i]]))
        if len(separate) >= 10 and separate[0] == copy_id:
            current_qty = int(separate[9])
            new_qty = current_qty + change
            if new_qty < 0:
                return False
            separate[9] = str(new_qty)
            lines[i] = ",".join(separate) + "\n"
            book_csv = open("books.csv", "w")
            book_csv.writelines(lines)
            book_csv.close()
            return True
    return False

def check_loan_returned(loan_id):
    with open("loans.csv", "r", newline="") as loan_csv:
        lines = loan_csv.readlines()

    for line in lines:
        if line.strip() == "" or line.startswith("LoanId"):
            continue
        separate = next(csv.reader([line]))
        if len(separate) >= 7 and separate[0] == loan_id:
            return separate[5] != ""
    return "not_found"

def option_checkout(terminal_width):
    
    from time import sleep
    from datetime import datetime, timedelta

    print("Please enter the member details below:")
    member_id = memberID_loan_check()

    if check_memberID_loans(member_id) == False:
        print("[ERROR]: Member ID not found in system.")
        input("\nPress Enter to return to Loan Menu...")
        return

    current_loans = get_member_active_loans(member_id)
    member_name = get_member_name_loans(member_id)

    print(f"\nMember: {member_name}")
    print(f"Current Active Loans: {current_loans}")

    num_books = num_books_check()

    if current_loans + num_books > 10:
        print(f"[ERROR]: Cannot borrow {num_books} more book(s).")
        print(f"Current active loans: {current_loans}")
        print(f"Maximum allowed: 10")
        input("\nPress Enter to return to Loan Menu...")
        return

    duration = loan_duration_check()

    borrow_date = datetime.now().strftime("%Y-%m-%d")
    due_date = (datetime.now() + timedelta(days=duration)).strftime("%Y-%m-%d")

    book_list = []

    for i in range(num_books):
        print(f"\n--- Book {i+1} of {num_books} ---")
        copy_id = copyID_loan_check()

        duplicate = False
        for j in range(0, len(book_list)):
            if book_list[j] == copy_id:
                duplicate = True
                break

        if duplicate == True:
            print("[ERROR]: This CopyID has already been added to this loan.")
            continue

        availability = check_copyID_available(copy_id)

        if availability == "not_found":
            print("[ERROR]: CopyID not found in system.")
            continue

        if availability == False:
            print("[ERROR]: Book is not available (Quantity = 0).")
            continue

        book_title = get_book_title_loans(copy_id)
        book_list.append(copy_id)
        print(f"[INFO]: '{book_title}' added to loan list.")

    if len(book_list) == 0:
        print("\n[ERROR]: No valid books to borrow.")
        input("\nPress Enter to return to Loan Menu...")
        return

    print("-"*terminal_width)
    print("\nLoan Summary")
    print("-"*terminal_width)
    print(f"- Member: {member_name}")
    print(f"- Borrow Date: {borrow_date}")
    print(f"- Due Date: {due_date}")
    print(f"- Books to borrow:")
    for c in book_list:
        print(f"    - {c} | {get_book_title_loans(c)}")
    print("-"*terminal_width)

    confirm = input("Confirm loan? (y/n): ").lower()
    if confirm not in ("y", "yes"):
        print("\n[INFO]: Loan cancelled.")
        input("\nPress Enter to return to Loan Menu...")
        return

    loan_ids = []
    for c in book_list:
        loan_id = get_next_loanID()
        loan_ids.append(loan_id)

        with open("loans.csv", "a", newline="") as loan_csv:
            writer = csv.writer(loan_csv)
            writer.writerow([loan_id, member_id, c, borrow_date, due_date, "", ""])

        update_book_quantity(c, -1)

    update_member_loan_count(member_id, len(book_list))

    print("\n[INFO]: Loan successful!")
    print("Loan IDs:")
    for lid in loan_ids:
        print(f"  - {lid}")
    main.undo_stack.append(("BORROW", loan_ids, member_id, len(book_list)))
    input("\nPress Enter to return to Loan Menu...")

# Function: Find active loan by CopyID + MemberID
def find_active_loan(copy_id, member_id):
    with open("loans.csv", "r", newline="") as loan_csv:
        lines = loan_csv.readlines()

    for line in lines:
        if line.strip() == "" or line.startswith("LoanId"):
            continue
        separate = next(csv.reader([line]))
        if len(separate) >= 7 and separate[2] == copy_id and separate[1] == member_id and separate[5] == "":
            return separate[0]
    return "not_found"

def process_return(terminal_width, loan_id):
    from datetime import datetime
    from time import sleep

    with open("loans.csv", "r", newline="") as loan_csv:
        lines = loan_csv.readlines()

    updated = False

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue
        if lines[i].startswith("LoanId"):
            continue

        separate = next(csv.reader([lines[i]]))
        if len(separate) >= 7 and separate[0] == loan_id:
            member_id = separate[1]
            copy_id = separate[2]
            borrow_date = separate[3]
            due_date = separate[4]

            today = datetime.now().strftime("%Y-%m-%d")

            due = datetime.strptime(due_date, "%Y-%m-%d")
            now = datetime.strptime(today, "%Y-%m-%d")
            days_late = (now - due).days

            if days_late < 0:
                days_late = 0

            fine = days_late * 5

            print("-"*terminal_width)
            print("Return Summary")
            print("-"*terminal_width)
            print(f"- Loan ID: {loan_id}")
            print(f"- Member: {get_member_name_loans(member_id)}")
            print(f"- Book: {get_book_title_loans(copy_id)}")
            print(f"- Borrow Date: {borrow_date}")
            print(f"- Due Date: {due_date}")
            print(f"- Days Late: {days_late}")
            print(f"- Fine Amount: ${fine}")
            print("-"*terminal_width)

            confirm = input("Confirm return? (y/n): ").lower()
            if confirm not in ("y", "yes"):
                print("\n[INFO]: Return cancelled.")
                input("\nPress Enter to return to Loan Menu...")
                return

            change = 0
            if fine > 0:
                paid = payment_check(fine)
                change = paid - fine
                print(f"\n[INFO]: Fine paid: ${paid:.2f}")
                print(f"[INFO]: Change: ${change:.2f}")

            separate[5] = today
            separate[6] = str(fine)
            lines[i] = ",".join(separate) + "\n"
            updated = True
            break

    if updated == True:
        loan_csv = open("loans.csv", "w")
        loan_csv.writelines(lines)
        loan_csv.close()

        update_book_quantity(copy_id, 1)
        update_member_loan_count(member_id, -1)

        print(f"\n[INFO]: Loan '{loan_id}' returned successfully.")
        main.undo_stack.append(("RETURN", loan_id, member_id, copy_id, fine))
        input("\nPress Enter to return to Loan Menu...")

# Function: Option 4 - Process a Loan Return
def option_return(terminal_width):
    
    from time import sleep

    options = """
    [1] Return by Loan ID
    [2] Return by CopyID + Member ID
    [0] Back to Loan Menu
    """

    print("\nProcess a Loan Return")
    print("-"*terminal_width)
    print(options)
    print("-"*terminal_width)

    choice_opt1 = "0-2"
    choice_opt2 = {"0", "1", "2"}
    choice_opt3 = "0 and 2"

    user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

    if user_choice == "0":
        print("\nReturning back to Loan Menu...\n\n")
        return

    elif user_choice == "1":
        loan_id = input("- Loan ID: ").strip()
        loan_status = check_loan_returned(loan_id)

        if loan_status == "not_found":
            print("[ERROR]: Loan ID not found.")
            input("\nPress Enter to return to Loan Menu...")
            return

        if loan_status == True:
            print("[ERROR]: This loan has already been returned.")
            input("\nPress Enter to return to Loan Menu...")
            return

        process_return(terminal_width, loan_id)

    elif user_choice == "2":
        member_id = memberID_loan_check()
        print("\nHow many books is the member returning?")
        num_returns = num_books_check()

        for i in range(num_returns):
            print(f"\n--- Book {i+1} of {num_returns} ---")
            copy_id = copyID_loan_check()

            loan_id = find_active_loan(copy_id, member_id)
            if loan_id == "not_found":
                print("[ERROR]: No active loan found for this member and book.")
                continue

            process_return(terminal_width, loan_id)

# Function: Selection for user
def loan_selection(terminal_width):

    from time import sleep

    while True:
        options = """
        [1] Process a Loan Checkout
        [2] Process a Loan Return
        [0] Back to Main Menu
        """

        print("\n"*10)
        print("\n\n" + "="*terminal_width)
        print("\n" + "LOAN SERVICES".center(terminal_width) + "\n")
        print("="*terminal_width)

        print(options)
        print("-"*terminal_width)

        choice_opt1 = "0-2"
        choice_opt2 = {"0", "1", "2"}
        choice_opt3 = "0 and 2"

        user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

        if user_choice == "0":
            print("\nReturning back to Main Menu...\n\n")
            print("="*terminal_width)
            sleep(0.5)
            return
        elif user_choice == "1":
            print("\n" + "="*terminal_width + "\n")
            option_checkout(terminal_width)
        else:
            print("\n" + "="*terminal_width + "\n")
            option_return(terminal_width)