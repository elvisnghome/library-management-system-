# Manage Library Members (Add, View, Update)

""""REUSEABLE FUNCTIONS"""
# Check whether the name exists in the CSV file
def check_name(name):
    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()

    csv_not_empty = "not_empty" #True

    if len(lines) == 2 and (lines[1] == "\n" or lines[1] == "\r\n"): # Windows might create it as \r\n
        csv_not_empty = "empty" #False
        member_csv.close()
        return csv_not_empty
    
    if csv_not_empty == "not_empty":
        # Check duplicated names
        for i in lines:
            if i == "\n" or i == "\r\n":
                continue
            # The members.csv file always contains a trailing empty line after the last member. If this blank line is not skipped, the program will try to split an empty string into fields and then access the name or email field, which causes an IndexError and crashes the program.
            # To prevent this, a simple condition is added at the start of the duplicate‑checking loop: any line that consists only of a newline character (\n or \r\n) is skipped. This makes the program robust regardless of whether the file is empty or contains many members.”
            
            separate = i.split(",")

            name_exist = separate[1]
            
            if name_exist == name:
                member_csv.close()
                return True
        else:
            member_csv.close()
            return False

# Check whether the email exists in the CSV file
def check_email(email):
        member_csv = open("members.csv", "r")
        lines = member_csv.readlines()

        csv_not_empty = "not_empty" #True
        
        if len(lines) == 2 and (lines[1] == "\n" or lines[1] == "\r\n"): # Windows might create it as \r\n
            csv_not_empty = "empty" #False
            member_csv.close()
            return csv_not_empty
        
        if csv_not_empty == "not_empty":
            for i in lines:
                if i == "\n" or i == "\r\n":
                    continue
                
                separate = i.split(",")
                email_exist = separate[2]
                
                if email_exist == email:
                    member_csv.close()
                    return True
            else:
                member_csv.close()
                return False

# Check whether the member ID exists in the CSV file
def check_memberID(memberID):
        member_csv = open("members.csv", "r")
        lines = member_csv.readlines()

        csv_not_empty = "not_empty" #True
        
        if len(lines) == 2 and (lines[1] == "\n" or lines[1] == "\r\n"): # Windows might create it as \r\n
            csv_not_empty = "empty" #False
            member_csv.close()
            return csv_not_empty
        
        if csv_not_empty == "not_empty":
            for i in lines:
                if i == "\n" or i == "\r\n":
                    continue
                
                separate = i.split(",")
                id_exist = separate[0]
                
                if id_exist == memberID:
                    member_csv.close()
                    return True
            else:
                member_csv.close()
                return False

# Function: Checking First and Last name
def name_checker(arg2):
    import main

    num_symbols = "0123456789!@#$%^&*()_+-=[]{}|;:',.<>?/~`" + '"'

    has_invalid = True
    attempt = 0

    while has_invalid:
        has_invalid = False

        arg1 = input(f"{arg2} name: ").strip().lower()

        for i in arg1:
            if i in num_symbols:
                has_invalid = True
                print(f"[ERROR]: {arg2} name must not contain numbers or symbols.")
                attempt += 1
                break

        if arg1 == "":
            has_invalid = True
            print(f"[ERROR]: {arg2} name must not be left empty.")
            attempt += 1
        
        if attempt == 5:
            main.human_verification()
            attempt = 0
    
    return arg1.capitalize()            

# Function: Checking email address
def email_checker():
    import main

    attempt = 0
    while True:
        email = input("- Email Address: ").strip().lower()
        valid = True

        if email == "" or " " in email or email.count("@") != 1:
            valid = False
        else:
            local, domain = email.split("@")
            if local == "" or domain == "" or "." not in domain:
                valid = False
            elif domain.startswith(".") or domain.endswith(".") or ".." in email:
                valid = False
            elif local.startswith(".") or local.endswith("."):
                valid = False
            elif any(ch in email for ch in ",;<>\\/\n\r"):
                valid = False

        if valid:
            return email
        print("[ERROR]: Enter a valid email address.")
        attempt += 1
        if attempt == 5:
            main.human_verification()
            attempt = 0

def memberID_checker():
    import main

    attempt = 0
    while True:
        member_id = input("- Member ID: ").strip()
        if len(member_id) > 1 and member_id[0] == "M" and member_id[1:].isdigit() and int(member_id[1:]) > 1000:
            return member_id
        print("[ERROR]: Enter a Member ID in the format M followed by a number greater than 1000.")
        attempt += 1
        if attempt == 5:
            main.human_verification()
            attempt = 0

def printMemberDetails(terminal_width, num, var):
    from datetime import datetime

    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()
    member_csv.close()

    found = False

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        if lines[i].startswith("MemberID"):
            continue

        columns = lines[i].strip().split(",")

        if len(columns) >= 4 and columns[num].lower() == var.lower():
            memberID = columns[0]
            name = columns[1]
            email = columns[2]
            active_loans = columns[3]

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print("-"*terminal_width + "\n")
            print("Member Search Results:")
            print("-"*terminal_width)
            print(f"- Member ID: {memberID}")
            print(f"- Name: {name}")
            print(f"- Email Address: {email}")
            print(f"- Active Loans: {active_loans}")
            print(f"- As of: {current_time}")
            print("-"*terminal_width)

            found = True
            break

    if found == False:
        print("[ERROR]: Member not found in system.")
        print("Returning back to Manage Library Members menu...\n\n")

# Function: Display member details without pause
def showMemberDetails(terminal_width, num, var):
    from datetime import datetime

    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()
    member_csv.close()

    found = False

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        if lines[i].startswith("MemberID"):
            continue

        columns = lines[i].strip().split(",")

        if len(columns) >= 4 and columns[num].lower() == var.lower():
            memberID = columns[0]
            name = columns[1]
            email = columns[2]
            active_loans = columns[3]

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            print("-"*terminal_width + "\n")
            print("Member Search Results:")
            print("-"*terminal_width)
            print(f"- Member ID: {memberID}")
            print(f"- Name: {name}")
            print(f"- Email Address: {email}")
            print(f"- Active Loans: {active_loans}")
            print(f"- As of: {current_time}")
            print("-"*terminal_width)

            found = True
            break

    if found == False:
        print("[ERROR]: Member not found in system.")
        print("Returning back to Manage Library Members menu...\n\n")

# Function: Display all members sorted by Active Loans descending
def printAllMembers(terminal_width):
    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()
    member_csv.close()

    members = []

    for i in lines:
        if i == "\n" or i == "\r\n":
            continue
        if i.startswith("MemberID"):
            continue

        columns = i.strip().split(",")
        if len(columns) >= 4:
            members.append(columns)

    # Sort by Active Loans descending (index 3)
    for i in range(len(members)):
        for j in range(0, len(members)-i-1):
            if int(members[j][3]) < int(members[j+1][3]):
                temp = members[j]
                members[j] = members[j+1]
                members[j+1] = temp

    print("-"*terminal_width)
    print("All Members (Sorted by Active Loans):")
    print("-"*terminal_width)

    if len(members) == 0:
        print("[INFO]: No members found in the system.")
        print("-"*terminal_width)
    else:
        for m in members:
            print(f"- {m[0]} | {m[1]} | {m[2]} | Active Loans: {m[3]}")
            print("-"*terminal_width)

# Function: Add a New Member
def option1(terminal_width):
    from time import sleep

    print("Please enter the following member details: ")

    first_name = name_checker("- First")
    last_name = name_checker("- Last")

    name = first_name + " " + last_name

    name_cont = check_name(name)

    if name_cont == False or name_cont == "empty":
        email = email_checker()

        email_cont = check_email(email)

        if email_cont == True:
            print(f"[ERROR]: Email '{email}' already exists in the system.")
            print("Returning back to the Manage Library Members menu...\n\n")
            sleep(0.5)
            return
        elif email_cont == False or email_cont == "empty":
            member_csv = open("members.csv", "r")
            lines = member_csv.readlines()
            member_csv.close()

            last_member_num = 1000

            for i in lines:
                if i == "\n" or i == "\r\n":
                    continue
                if i.startswith("MemberID"):
                    continue

                separate = i.split(",")
                if len(separate) >= 1 and separate[0].startswith("M"):
                    num_part = separate[0].replace("M", "")
                    if num_part.isdigit():
                        num = int(num_part)
                        if num > last_member_num:
                            last_member_num = num

            print("-"*terminal_width)
            print("\nPlease confirm the following details: ")
            print(f"- Name: {name}")
            print(f"- Email Address: {email}")
            confirm = input("\nDo you want to add this member? (y/n) ").lower()

            if confirm in ("y", "yes"):
                member_csv = open("members.csv", "a")
                member_id = f"M{last_member_num + 1}"
                member_csv.write(member_id + "," + name + "," + email + ",0\n")    
                member_csv.close()
                
                print(f"\n[INFO]: Member '{name}' added successfully with ID '{member_id}'.")
                input("\nPress Enter to return to the Manage Library Members menu...")
            else:
                print("\n[INFO]: Member addition cancelled.")
                print("Returning back to the Manage Library Members menu...\n\n")
                sleep(0.5)
                return
    elif name_cont == True:
        print(f"[ERROR]: Name '{name}' already exists in the system.")
        print("Returning back to the Manage Library Members menu...\n\n")
        sleep(0.5)
        return

# Function: Visit Member Details
def option2(terminal_width):
    import main
    from time import sleep

    options = """
    [1] Search by Member ID
    [2] Search by Name
    [3] Search by Email
    [4] View All Members
    [0] Back to Member Menu
    """

    print("\nVisit Member Details")
    print("-"*terminal_width)
    print(options)
    print("-"*terminal_width)

    choice_opt1 = "0-4"
    choice_opt2 = {"0", "1", "2", "3", "4"}
    choice_opt3 = "0 and 4"

    user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

    if user_choice == "0":
        print("\nReturning back to Member Menu...\n\n")
        print("="*terminal_width)
        sleep(0.5)
        return
    elif user_choice == "1":
        id = memberID_checker()
        id_status = check_memberID(id)

        if id_status == True:
            printMemberDetails(terminal_width, 0, id)
            input("\nPress Enter to return to the Manage Library Members menu...")
        else:
            print("[ERROR]: Member ID not found in system.")
            print("Returning back to the Manage Library Members menu...\n\n")
            sleep(1.0)
            return
    elif user_choice == "2":
        first_name = name_checker("- First")
        last_name = name_checker("- Last")
        name = first_name + " " + last_name

        name_status = check_name(name)
        
        if name_status == True:
            printMemberDetails(terminal_width, 1, name)
            input("\nPress Enter to return to the Manage Library Members menu...")
        else:
            print("[ERROR]: Name not found in system.")  
            print("Returning back to the Manage Library Members menu...\n\n")
            sleep(1.0)
            return
    elif user_choice == "3":
        email = email_checker()
        email_status = check_email(email)

        if email_status == True:
            printMemberDetails(terminal_width, 2, email)
            input("\nPress Enter to return to the Manage Library Members menu...")
        else:
            print("[ERROR]: Email address not found in system.")
            print("Returning back to the Manage Library Members menu...\n\n")
            sleep(1.0)
            return
    elif user_choice == "4":
        printAllMembers(terminal_width)
        input("\nPress Enter to return to the Manage Library Members menu...")

# Function: Update a Member
def option3(terminal_width):
    import main
    from time import sleep

    print("Please enter the Member ID to begin updating:")
    id = memberID_checker()
    id_status = check_memberID(id)

    if id_status == True:
        showMemberDetails(terminal_width, 0, id)

        options = """
        [1] Name
        [2] Email
        [0] Cancel and Back to Member Menu
        """

        print("\nSelect the field you want to update:")
        print("-"*terminal_width)
        print(options)
        print("-"*terminal_width)

        choice_opt1 = "0-2"
        choice_opt2 = {"0", "1", "2"}
        choice_opt3 = "0 and 2"

        user_choice = main.get_user_choice(options, choice_opt1, choice_opt2, choice_opt3)

        if user_choice == "0":
            print("\n[INFO]: Update cancelled.")
            print("Returning to the Manage Library Members menu...\n\n")
            sleep(0.5)
            return

        elif user_choice == "1":
            print("\nPlease enter the new name:")
            first_name = name_checker("- First")
            last_name = name_checker("- Last")
            new_name = first_name + " " + last_name

            name_status = check_name(new_name)

            if name_status == True:
                print(f"[ERROR]: Name '{new_name}' already exists in the system.")
                print("Returning to the Manage Library Members menu...\n\n")
                sleep(0.5)
                return

            update_status = update_member_field(id, "Name", new_name)

            if update_status == True:
                print(f"\n[INFO]: Member '{id}' name updated successfully to '{new_name}'.")
                input("\nPress Enter to return to the Manage Library Members menu...")
                return
            else:
                print("\n[ERROR]: Update failed. Please try again.")
                sleep(0.5)
                return

        elif user_choice == "2":
            print("\nPlease enter the new email:")
            new_email = email_checker()

            email_status = check_email(new_email)

            if email_status == True:
                print(f"[ERROR]: Email '{new_email}' already exists in the system.")
                print("Returning to the Manage Library Members menu...\n\n")
                sleep(0.5)
                return

            update_status = update_member_field(id, "Email", new_email)

            if update_status == True:
                print(f"\n[INFO]: Member '{id}' email updated successfully to '{new_email}'.")
                input("\nPress Enter to return to the Manage Library Members menu...")
                return
            else:
                print("\n[ERROR]: Update failed. Please try again.")
                sleep(0.5)
                return

    else:
        print("[ERROR]: No member with that ID was found.")
        print("Returning back to the Manage Library Members menu...\n\n")
        sleep(1.0)
        return

# Function: Update a specific field for a member
def update_member_field(memberID, field, new_value):
    member_csv = open("members.csv", "r")
    lines = member_csv.readlines()
    member_csv.close()

    updated = False

    for i in range(0, len(lines)):
        if lines[i] == "\n" or lines[i] == "\r\n":
            continue

        separate = lines[i].strip().split(",")

        if len(separate) >= 3 and separate[0] == memberID:
            if field == "Name":
                separate[1] = new_value
            elif field == "Email":
                separate[2] = new_value

            lines[i] = ",".join(separate) + "\n"
            updated = True
            break

    if updated == True:
        member_csv = open("members.csv", "w")
        member_csv.writelines(lines)
        member_csv.close()
        return True
    else:
        return False

# Function: Selection for user
def member_selection(terminal_width):
    # Importing inside a function avoid circular import
    import main
    from time import sleep
    
    while True:
        options = """
        [1] Add a New Member
        [2] Visit Member Details
        [3] Update a Member
        [0] Back to Main Menu
        """
        
        print("\n"*10)
        print("\n\n" + "="*terminal_width)
        print("\n" + "MANAGE LIBRARY MEMBERS".center(terminal_width) + "\n")
        print("="*terminal_width)

        print(options)

        print("-"*terminal_width)

        choice_opt1 = "0-3"
        choice_opt2 = {"0", "1", "2", "3"}
        choice_opt3 = "0 and 3"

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
        else:
            print("\n" + "="*terminal_width + "\n")
            option3(terminal_width)   