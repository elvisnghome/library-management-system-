# System Reports

import sys
main = sys.modules['__main__']

# Helper: Get member name from MemberID
def get_member_name(member_id):
    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()
    member_csv.close()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("MemberID"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 4 and separate[0] == member_id:
            return separate[1]
    return "Unknown"

# Helper: Get book title from CopyID
def get_book_title(copy_id):
    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("CopyID"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 10 and separate[0] == copy_id:
            return separate[1]
    return "Unknown"

# ----- Merge Sort (Chapter 6.3) -----
def merge_lists(left, right, key_index, ascending):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        left_val = left[i][key_index]
        right_val = right[j][key_index]

        # Try numeric comparison first
        use_numeric = True
        try:
            left_num = float(left_val)
            right_num = float(right_val)
        except ValueError:
            use_numeric = False

        if use_numeric == True:
            if ascending:
                condition = left_num <= right_num
            else:
                condition = left_num >= right_num
        else:
            left_val = left_val.lower()
            right_val = right_val.lower()
            if ascending:
                condition = left_val <= right_val
            else:
                condition = left_val >= right_val

        if condition:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1
    
    # Add remaining items (NO SLICING)
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1
    return result

def merge_sort(data, key_index, ascending):
    if len(data) <= 1:
        return data
    
    mid = len(data) // 2
    
    # Split into left and right using loops (NO SLICING)
    left = []
    for i in range(0, mid):
        left.append(data[i])
    
    right = []
    for i in range(mid, len(data)):
        right.append(data[i])
    
    left = merge_sort(left, key_index, ascending)
    right = merge_sort(right, key_index, ascending)
    return merge_lists(left, right, key_index, ascending)

# Function: View All Active Loans
def report_active_loans(terminal_width):
    from datetime import datetime

    loan_csv = open("loans.csv", "r")
    lines = loan_csv.readlines()
    loan_csv.close()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    active_loans = []

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("LoanId"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 7 and separate[5] == "":
            active_loans.append(separate)

    # Sort by DueDate (index 4) using Merge Sort
    active_loans = merge_sort(active_loans, 4, True)

    print("-"*terminal_width)
    print("Active Loans Report")
    print("-"*terminal_width)
    print(f"As of: {current_time}")
    print(f"Total Active Loans: {len(active_loans)}")
    print("-"*terminal_width)

    if len(active_loans) == 0:
        print("[INFO]: No active loans found.")
    else:
        for loan in active_loans:
            member_name = get_member_name(loan[1])
            book_title = get_book_title(loan[2])
            print(f"- {loan[0]:<5.5} | {member_name:<{int(terminal_width*0.2)-11}.{int(terminal_width*0.2)-11}} | {book_title:<{int(terminal_width*0.6)-10}.{int(terminal_width*0.6)-10}} | Due: {loan[4]:>10.10}")
            print("-"*terminal_width)

        create_file = input("\nWould you like to save this report as a text file? (Y/N): ").strip().upper()

        if create_file == "Y" or create_file == "YES":
            from time import sleep
            import os

            default_filename = f"report_active_loans_{datetime.now().strftime('%Y-%m-%d')}.txt"

            custom_filename = input(f"Enter a filename (or press Enter to use default '{default_filename}'): ").strip()
            if custom_filename == "":
                filename = default_filename
            else:
                filename = custom_filename if custom_filename.endswith(".txt") else f"{custom_filename}.txt"

            if os.path.exists(filename):
                overwrite = input(f"The file '{filename}' already exists. Overwrite? (Y/N): ").strip().upper()
                if overwrite != "Y" and overwrite != "YES":
                    print("File creation canceled.")
                    return

            with open(filename, "w") as file:
                file.write("=" * 60 + "\n")
                file.write("Report: Active Loans\n")
                file.write("As of: " + current_time + "\n")
                file.write("Total Active Loans: " + str(len(active_loans)) + "\n")
                file.write("=" * 60 + "\n\n")

                for loan in active_loans:
                    member_name = get_member_name(loan[1])
                    book_title = get_book_title(loan[2])
                    file.write(f"Loan ID   : {loan[0]}\n")
                    file.write(f"Member    : {member_name}\n")
                    file.write(f"Book      : {book_title}\n")
                    file.write(f"Due Date  : {loan[4]}\n")
                    file.write("-" * 60 + "\n")

                file.write("\n" + "=" * 60 + "\n")
                file.write("End of Report\n")
                file.write("=" * 60 + "\n")
            sleep(0.5)

            print(f"\nReport successfully saved to '{filename}'!")

    input("\nPress Enter to return to Reports menu...")

# Function: View Overdue Books
def report_overdue_books(terminal_width):
    from datetime import datetime

    loan_csv = open("loans.csv", "r")
    lines = loan_csv.readlines()
    loan_csv.close()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    today = datetime.now().strftime("%Y-%m-%d")

    overdue = []

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("LoanId"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 7 and separate[5] == "":
            if separate[4] < today:
                overdue.append(separate)

    # Sort by DueDate (oldest first) using Merge Sort
    overdue = merge_sort(overdue, 4, True)

    print("-"*terminal_width)
    print("Overdue Books Report")
    print("-"*terminal_width)
    print(f"As of: {current_time}")
    print(f"Total Overdue Loans: {len(overdue)}")
    print("-"*terminal_width)

    if len(overdue) == 0:
        print("[INFO]: No overdue books found.")
    else:
        for loan in overdue:
            member_name = get_member_name(loan[1])
            book_title = get_book_title(loan[2])
            print(f"- {loan[0]:<5.5} | {member_name:<{int(terminal_width*0.2)-11}.{int(terminal_width*0.2)-11}} | {book_title:<{int(terminal_width*0.6)-10}.{int(terminal_width*0.6)-10}} | Due: {loan[4]:>10.10}")
            print("-"*terminal_width)

        create_file = input("\nWould you like to save this report as a text file? (Y/N): ").strip().upper()

        if create_file == "Y" or create_file == "YES":
            from time import sleep
            import os

            default_filename = f"report_overdue_books_{datetime.now().strftime('%Y-%m-%d')}.txt"

            custom_filename = input(f"Enter a filename (or press Enter to use default '{default_filename}'): ").strip()
            if custom_filename == "":
                filename = default_filename
            else:
                filename = custom_filename if custom_filename.endswith(".txt") else f"{custom_filename}.txt"

            if os.path.exists(filename):
                overwrite = input(f"The file '{filename}' already exists. Overwrite? (Y/N): ").strip().upper()
                if overwrite != "Y" and overwrite != "YES":
                    print("File creation canceled.")
                    return

            with open(filename, "w") as file:
                file.write("=" * 60 + "\n")
                file.write("Report: Overdue Books\n")
                file.write("As of: " + current_time + "\n")
                file.write("Total Overdue Loans: " + str(len(overdue)) + "\n")
                file.write("=" * 60 + "\n\n")

                for loan in overdue:
                    member_name = get_member_name(loan[1])
                    book_title = get_book_title(loan[2])
                    file.write(f"Loan ID   : {loan[0]}\n")
                    file.write(f"Member    : {member_name}\n")
                    file.write(f"Book      : {book_title}\n")
                    file.write(f"Due Date  : {loan[4]}\n")
                    file.write("-" * 60 + "\n")

                file.write("\n" + "=" * 60 + "\n")
                file.write("End of Report\n")
                file.write("=" * 60 + "\n")
            sleep(0.5)

            print(f"\nReport successfully saved to '{filename}'!")

    input("\nPress Enter to return to Reports menu...")

# Function: View Members with Active Loans
def report_members_active(terminal_width):
    from datetime import datetime

    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()
    member_csv.close()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    members_with_loans = []

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("MemberID"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 4 and int(separate[3]) > 0:
            members_with_loans.append(separate)

    # Sort by Active Loans (index 3) using Merge Sort (descending)
    members_with_loans = merge_sort(members_with_loans, 3, False)

    print("-"*terminal_width)
    print("Members with Active Loans Report")
    print("-"*terminal_width)
    print(f"As of: {current_time}")
    print(f"Total Members with Active Loans: {len(members_with_loans)}")
    print("-"*terminal_width)

    if len(members_with_loans) == 0:
        print("[INFO]: No members with active loans found.")
    else:
        for member in members_with_loans:
            print(f"- {member[0]:<5.5} | {member[1]:<{int(terminal_width*0.2)}.{int(terminal_width*0.2)}} | Active Loans: {member[3]:>2.2}")
            print("-"*terminal_width)

        create_file = input("\nWould you like to save this report as a text file? (Y/N): ").strip().upper()

        if create_file == "Y" or create_file == "YES":
            from time import sleep
            import os

            default_filename = f"report_members_active_loans_{datetime.now().strftime('%Y-%m-%d')}.txt"

            custom_filename = input(f"Enter a filename (or press Enter to use default '{default_filename}'): ").strip()
            if custom_filename == "":
                filename = default_filename
            else:
                filename = custom_filename if custom_filename.endswith(".txt") else f"{custom_filename}.txt"

            if os.path.exists(filename):
                overwrite = input(f"The file '{filename}' already exists. Overwrite? (Y/N): ").strip().upper()
                if overwrite != "Y" and overwrite != "YES":
                    print("File creation canceled.")
                    return

            with open(filename, "w") as file:
                file.write("=" * 60 + "\n")
                file.write("Report: Members with Active Loans\n")
                file.write("As of: " + current_time + "\n")
                file.write("Total Members with Active Loans: " + str(len(members_with_loans)) + "\n")
                file.write("=" * 60 + "\n\n")

                for member in members_with_loans:
                    file.write(f"Member ID     : {member[0]}\n")
                    file.write(f"Name          : {member[1]}\n")
                    file.write(f"Email         : {member[2]}\n")
                    file.write(f"Active Loans  : {member[3]}\n")
                    file.write("-" * 60 + "\n")

                file.write("\n" + "=" * 60 + "\n")
                file.write("End of Report\n")
                file.write("=" * 60 + "\n")
            sleep(0.5)

            print(f"\nReport successfully saved to '{filename}'!")

    input("\nPress Enter to return to Reports menu...")

# Function: View All Books Summary
def report_all_books(terminal_width):
    from datetime import datetime

    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total_books = 0
    available_books = 0
    unavailable_books = 0

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("CopyID"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 10:
            total_books += 1
            qty = int(separate[9])
            if qty > 0:
                available_books += 1
            else:
                unavailable_books += 1

    print("-"*terminal_width)
    print("All Books Summary Report")
    print("-"*terminal_width)
    print(f"As of: {current_time}")
    print(f"Total Titles: {total_books}")
    print(f"Titles with Available Copies: {available_books}")
    print(f"Titles with Zero Available Copies: {unavailable_books}")
    print("-"*terminal_width)

    input("\nPress Enter to return to Reports menu...")

# Function: View Total Fines Collected
def report_fines(terminal_width):
    from datetime import datetime

    loan_csv = open("loans.csv", "r")
    lines = loan_csv.readlines()
    loan_csv.close()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total_fines = 0.0
    returned_with_fine = []

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("LoanId"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 7 and separate[5] != "":
            fine = float(separate[6])
            if fine > 0:
                total_fines += fine
                returned_with_fine.append(separate)

    print("-"*terminal_width)
    print("Total Fines Recorded Report")
    print("-"*terminal_width)
    print(f"As of: {current_time}")
    print(f"Total Fines Recorded: ${round(total_fines, 2)}")
    print("-"*terminal_width)

    if len(returned_with_fine) == 0:
        print("[INFO]: No fines collected.")
    else:
        for loan in returned_with_fine:
            member_name = get_member_name(loan[1])
            book_title = get_book_title(loan[2])
            print(f"- {loan[0]:<5.5} | {member_name:<{int(terminal_width*0.2)-11}.{int(terminal_width*0.2)-11}} | {book_title:<{int(terminal_width*0.6)-10}.{int(terminal_width*0.6)-10}} | Fine: ${round(float(loan[6]), 2):>7.7}")
            print("-"*terminal_width)

        create_file = input("\nWould you like to save this report as a text file? (Y/N): ").strip().upper()

        if create_file == "Y" or create_file == "YES":
            from time import sleep
            import os

            default_filename = f"report_fines_{datetime.now().strftime('%Y-%m-%d')}.txt"

            custom_filename = input(f"Enter a filename (or press Enter to use default '{default_filename}'): ").strip()
            if custom_filename == "":
                filename = default_filename
            else:
                filename = custom_filename if custom_filename.endswith(".txt") else f"{custom_filename}.txt"

            if os.path.exists(filename):
                overwrite = input(f"The file '{filename}' already exists. Overwrite? (Y/N): ").strip().upper()
                if overwrite != "Y" and overwrite != "YES":
                    print("File creation canceled.")
                    return

            with open(filename, "w") as file:
                file.write("=" * 60 + "\n")
                file.write("Report: Total Fines Recorded\n")
                file.write("As of: " + current_time + "\n")
                file.write("Total Fines Recorded: $" + str(round(total_fines, 2)) + "\n")
                file.write("=" * 60 + "\n\n")

                for loan in returned_with_fine:
                    member_name = get_member_name(loan[1])
                    book_title = get_book_title(loan[2])
                    file.write(f"Loan ID   : {loan[0]}\n")
                    file.write(f"Member    : {member_name}\n")
                    file.write(f"Book      : {book_title}\n")
                    file.write(f"Fine      : ${round(float(loan[6]), 2)}\n")
                    file.write("-" * 60 + "\n")

                file.write("\n" + "=" * 60 + "\n")
                file.write("End of Report\n")
                file.write("=" * 60 + "\n")
            sleep(0.5)

            print(f"\nReport successfully saved to '{filename}'!")

    input("\nPress Enter to return to Reports menu...")

# Function: View Books with Zero Quantity
def report_zero_quantity(terminal_width):
    from datetime import datetime

    book_csv = open("books.csv", "r")
    lines = book_csv.readlines()
    book_csv.close()

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    zero_books = []

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("CopyID"):
            continue

        separate = i.strip().split(",")
        if len(separate) >= 10 and int(separate[9]) == 0:
            zero_books.append(separate)

    print("-"*terminal_width)
    print("Books with Zero Quantity Report")
    print("-"*terminal_width)
    print(f"As of: {current_time}")
    print(f"Total Zero Quantity Titles: {len(zero_books)}")
    print("-"*terminal_width)

    if len(zero_books) == 0:
        print("[INFO]: No books with zero quantity found.")
    else:
        for book in zero_books:
            print(f"- {book[0]:<4.4} | {book[1]:<{int(terminal_width*0.4)-4}.{int(terminal_width*0.4)-4}} | {book[2]:<{int(terminal_width*0.23)}.{int(terminal_width*0.23)}} | Quantity: 0")
            print("-"*terminal_width)

        create_file = input("\nWould you like to save this report as a text file? (Y/N): ").strip().upper()

        if create_file == "Y" or create_file == "YES":
            from time import sleep
            import os

            default_filename = f"report_zero_quantity_{datetime.now().strftime('%Y-%m-%d')}.txt"

            custom_filename = input(f"Enter a filename (or press Enter to use default '{default_filename}'): ").strip()
            if custom_filename == "":
                filename = default_filename
            else:
                filename = custom_filename if custom_filename.endswith(".txt") else f"{custom_filename}.txt"

            if os.path.exists(filename):
                overwrite = input(f"The file '{filename}' already exists. Overwrite? (Y/N): ").strip().upper()
                if overwrite != "Y" and overwrite != "YES":
                    print("File creation canceled.")
                    return

            with open(filename, "w") as file:
                file.write("=" * 60 + "\n")
                file.write("Report: Books with Zero Quantity\n")
                file.write("As of: " + current_time + "\n")
                file.write("Total Zero Quantity Titles: " + str(len(zero_books)) + "\n")
                file.write("=" * 60 + "\n\n")

                for book in zero_books:
                    file.write(f"Copy ID   : {book[0]}\n")
                    file.write(f"Title     : {book[1]}\n")
                    file.write(f"Author    : {book[2]}\n")
                    file.write(f"ISBN      : {book[3]}\n")
                    file.write(f"Publisher : {book[4]}\n")
                    file.write(f"Year      : {book[5]}\n")
                    file.write(f"Genre     : {book[6]}\n")
                    file.write(f"Language  : {book[7]}\n")
                    file.write(f"Status    : {book[8]}\n")
                    file.write(f"Quantity  : {book[9]}\n")
                    file.write("-" * 60 + "\n")

                file.write("\n" + "=" * 60 + "\n")
                file.write("End of Report\n")
                file.write("=" * 60 + "\n")
            sleep(0.5)

            print(f"\nReport successfully saved to '{filename}'!")

    input("\nPress Enter to return to Reports menu...")

# Function: Reports menu
def report_selection(terminal_width):
    from time import sleep

    while True:
        options = """
        [1] Active Loans Report
        [2] Overdue Books Report
        [3] Members with Active Loans
        [4] All Books Summary
        [5] Total Fines Recorded
        [6] Books with Zero Quantity
        [0] Back to Main Menu
        """

        print("\n"*10)
        print("\n\n" + "="*terminal_width)
        print("\n" + "SYSTEM REPORTS".center(terminal_width) + "\n")
        print("="*terminal_width)

        print(options)
        print("-"*terminal_width)

        choice_opt1 = "0-6"
        choice_opt2 = {"0", "1", "2", "3", "4", "5", "6"}
        choice_opt3 = "0 and 6"

        user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

        if user_choice == "0":
            print("\nReturning back to Main Menu...\n\n")
            print("="*terminal_width)
            sleep(0.5)
            return
        elif user_choice == "1":
            report_active_loans(terminal_width)
        elif user_choice == "2":
            report_overdue_books(terminal_width)
        elif user_choice == "3":
            report_members_active(terminal_width)
        elif user_choice == "4":
            report_all_books(terminal_width)
        elif user_choice == "5":
            report_fines(terminal_width)
        elif user_choice == "6":
            report_zero_quantity(terminal_width)