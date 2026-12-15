# Importing built-in modules
import os
import csv
import sys
from datetime import datetime
from time import sleep

# Fetching terminal_size width
try:
    terminal_size = os.get_terminal_size().columns
    if terminal_size < 80:
        print("[ERROR]: Terminal is too small to display the details correctly.")
        print("[INFO]: Please enlarge the terminal window to at least 80 characters.")
        input("Press Enter to exit...")
        sys.exit()
except OSError:
    terminal_size = 80

# Attempting to import python files
try:
    import books_module
    import members_module
    import loans_module
    import reports_module
except ModuleNotFoundError:
    print("[ERROR]: Unable to load all Python files.") 
    print("Please ensure all Python files have been uploaded before running the program again.")
    sleep(1)
    sys.exit()

undo_stack = []
# Function: Too many incorrect attempts
def human_verification():
    print("-"*terminal_size)
    print("\n[SECURITY]: Too many failed attempts. Locking system for 5 seconds...\n")

    sleep(5)

    print("[SECURITY]: System unlocked. Please try again.")

    print("="*terminal_size)


# Function: Check if all CSV files exists
def check_csv_files():
    csv_file = {
        "books.csv": "CopyID,Title,Author,ISBN,Publisher,Publisher Year,Genre,Language,Status,Quantity\n",
        "members.csv": "MemberID,Name,Email,ActiveLoansCount\n",
        "loans.csv": "LoanId,MemberId,CopyId,BorrowDate,DueDate,ReturnDate,FineAmount\n"
    }

    for i in range(0, len(csv_file)):
        if os.path.exists(list(csv_file)[i]):
            sleep(0.3)
            print(f"[INFO]: '{list(csv_file)[i]}' loaded successfully.")

            with open(list(csv_file)[i], "r") as f:
                first_line = f.readline()
            
            if first_line != list(csv_file.values())[i]:
                print(f"[ERROR]: The header in '{list(csv_file)[i]}' is incorrect.")
                print("Please correct the file manually, then run the program again.")
                sleep(1)
                return False     
        else:
            print(f"[ERROR]: Missing '{list(csv_file)[i]}'")
            create_file = input("Create this file with correct headers? (y/n) ").lower()
            
            if create_file in ("y", "yes"):
                with open(list(csv_file)[i], "w") as f:
                    f.write(list(csv_file.values())[i])
                print(f"[INFO]: '{list(csv_file)[i]}' created successfully.\n")
            else:
                print("[ERROR]: Cannot proceed without all files.")
                sleep(1)
                return False
           
    return True

# Function: Count data rows in a CSV file
def count_csv_rows(filename):
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return 0

    count = 0
    for line in lines:
        if line == "\n" or line == "\r\n":
            continue
        if line.startswith("CopyID") or line.startswith("MemberID") or line.startswith("LoanId"):
            continue
        count += 1
    return count

# Function: Prints header
def print_header(current_date, current_time, status):
    print("="*terminal_size)
    print("\n" + "LIBRARY MANAGEMENT SYSTEM".center(terminal_size) + "\n")
    print("="*terminal_size)
    print(f"[System Date: {current_date}]")
    print(f"[System Time: {current_time}]")
    print(f"[Status: {status}]")
    print("="*terminal_size)

# Function: Handling user option input
def get_user_choice(options, choice_opt1, choice_opt2, choice_opt3):
    attempt = 0

    while True:
        option_input = input(f"Please select an option ({choice_opt1}): ")

        if option_input in choice_opt2:
            attempt = 0
            break
        else:
            if attempt < 4:
                print(f"[ERROR]: Invalid input. Please enter an integer between {choice_opt3}.")
                print("-"*terminal_size)
                attempt += 1
            else:
                human_verification()
                print(options)
                print("-"*terminal_size)
                attempt = 0
    return option_input

# Function: Undo the last action (reverse CSV changes)
def perform_undo(action):
    action_type = action[0]

    if action_type == "BORROW":
        loan_ids = action[1]
        member_id = action[2]

        loan_csv = open("loans.csv", "r")
        lines = loan_csv.readlines()
        loan_csv.close()

        copy_ids = []
        removed_ids = []
        new_lines = []

        for line in lines:
            if line.strip() == "":
                continue
            if line.startswith("LoanId"):
                new_lines.append(line)
                continue

            separate = next(csv.reader([line]))
            if len(separate) >= 7 and separate[0] in loan_ids and separate[5] == "":
                copy_ids.append(separate[2])
                removed_ids.append(separate[0])
            else:
                new_lines.append(line)

        if len(removed_ids) == 0:
            print("[ERROR]: The borrowing records could not be found. Undo was not performed.")
            return False

        loan_csv = open("loans.csv", "w")
        loan_csv.writelines(new_lines)
        loan_csv.close()

        for copy_id in copy_ids:
            loans_module.update_book_quantity(copy_id, 1)

        loans_module.update_member_loan_count(member_id, -len(removed_ids))
        return True

    elif action_type == "RETURN":
        loan_id = action[1]
        member_id = action[2]
        copy_id = action[3]

        loan_csv = open("loans.csv", "r")
        lines = loan_csv.readlines()
        loan_csv.close()

        found = False
        for i in range(0, len(lines)):
            if lines[i].strip() == "" or lines[i].startswith("LoanId"):
                continue
            separate = next(csv.reader([lines[i]]))
            if len(separate) >= 7 and separate[0] == loan_id and separate[5] != "":
                separate[5] = ""
                separate[6] = ""
                lines[i] = ",".join(separate) + "\n"
                found = True
                break

        if found == False:
            print("[ERROR]: The returned loan record could not be found. Undo was not performed.")
            return False

        loan_csv = open("loans.csv", "w")
        loan_csv.writelines(lines)
        loan_csv.close()

        loans_module.update_book_quantity(copy_id, -1)
        loans_module.update_member_loan_count(member_id, 1)
        return True

    return False
def main_options():
    current_date = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")

    print("\n"*20)
    print_header(current_date, current_time, "Loading files...")

    if check_csv_files():
        sleep(0.5)
        print_header(current_date, current_time, "All files loaded.")

        books_count = count_csv_rows("books.csv")
        members_count = count_csv_rows("members.csv")
        loans_count = count_csv_rows("loans.csv")

        print(f"[INFO]: {books_count} books loaded.")
        print(f"[INFO]: {members_count} members loaded.")
        print(f"[INFO]: {loans_count} loans loaded.")
        print("="*terminal_size)
    else:
        sys.exit()

    while True:
        options = """
        [1]  Browse & Search Book Inventory
        [2]  Manage Library Members
        [3]  Loan Services
        [4]  System Reports
        [5]  Undo Last Action
        [0]  Exit Program
        """

        print(options)
        print("-"*terminal_size)

        choice_opt1 = "0-5"
        choice_opt2 = {"0", "1", "2", "3", "4", "5"}
        choice_opt3 = "0 and 5"

        choice = get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

        if choice == "0":
            print("\nThank you for using the Library Management System. Goodbye!")
            sleep(1)
            sys.exit()
        elif choice == "1":
            books_module.book_selection(terminal_size)
        elif choice == "2":
            members_module.member_selection(terminal_size)
        elif choice == "3":
            loans_module.loan_selection(terminal_size)
        elif choice == "4":
            reports_module.report_selection(terminal_size)
        elif choice == "5":
            print("\n" + "="*terminal_size)
            if len(undo_stack) == 0:
                print("[INFO]: No actions to undo.")
            else:
                option_input = input(f"Please confirm to undo your latest loan transaction (y/n): ").lower()

                if option_input not in ("y", "yes"):
                    print("\n[INFO]: Undo was not performed.")
                else:
                    last_action = undo_stack[-1]

                    if last_action[0] == "RETURN" and len(last_action) >= 5 and last_action[4] > 0:
                        refund = input(
                            f"Has the fine of ${last_action[4]:.2f} been refunded? (y/n): "
                        ).strip().lower()

                        if refund not in ("y", "yes"):
                            print("[INFO]: Please refund the fine before undoing this return.")
                            input("\nPress Enter to continue...")
                            continue

                    print(f"[INFO]: Undoing action: {last_action[0]} (Loan ID: {last_action[1]})")

                    if perform_undo(last_action):
                        undo_stack.pop()
                        print("[INFO]: Undo complete.")
                    else:
                        print("[ERROR]: Undo failed. The action remains in the undo stack.")

                    print(f"Remaining actions in stack: {len(undo_stack)}")

            input("\nPress Enter to continue...")

# Function: Main function
def main():
    main_options()

if __name__ == "__main__":
    main()