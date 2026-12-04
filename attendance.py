def add_subject(subjects):
    
    subject_name = input("Enter Subject Name: ").strip().upper()

    if not subject_name:
        print("Subject name cannot be empty")
        return

    if subject_name in subjects:
        print("Subject Already Exists")
        return

    try:
        max_leaves = int(input("Enter Maximum Number of Leaves Allowed: "))
    except ValueError:
        print("Enter a Number")
        return

    if max_leaves < 0:
        print("Maximum Leaves Cannot be Negative")
        return
    
    subjects[subject_name] = {}
    subjects[subject_name]["max_leaves"] = max_leaves
    subjects[subject_name]["leaves_taken"] = 0

    print("Subject was Successfully Created") 

def mark_absence(subjects):
    
    if not subjects:
        print("No subjects have been added")
        return

    subject_name = input("Enter Subject Name: ").strip().upper()

    if subject_name not in subjects:
        print("Entered subject does not exist")
        return

    subjects[subject_name]["leaves_taken"] += 1

    leaves_remaining = subjects[subject_name]["max_leaves"] - subjects[subject_name]["leaves_taken"]

    if leaves_remaining > 0:
        print(f"You can take {leaves_remaining} more leaves in this subject")
    elif leaves_remaining == 0:
        print("You have reached the maximum number of leaves")
    else:
        print(f"You have exceeded the leave limit by {abs(leaves_remaining)}")

def view_attendance(subjects):
    
    if not subjects:
        print("No Subjects Have Been Added Yet")
        return

    print("=" * 25 + " ATTENDANCE RECORDS " + "=" * 25)
    print(f"{'Subject':<25}{'Allowed':>10}{'Taken':>10}{'Remaining':>12}{'Status':>12}")
    print("-" * 69)

    for name, details in subjects.items():
        max_leaves = details["max_leaves"]
        leaves_taken = details["leaves_taken"]
        leaves_remaining = max_leaves - leaves_taken

        if leaves_remaining >= 3:
            status = "Safe"
        elif leaves_remaining > 0:
            status = "Warning"
        elif leaves_remaining == 0:
            status = "At Limit"
        else:
            status = "Exceeded"
        
        print(f"{name:<25}{max_leaves:>10}{leaves_taken:>10}{leaves_remaining:>12}{status:>12}")
    
    print("-" * 69)

def undo_absence(subjects):
    
    if not subjects:
        print("No subjects have been added")
        return

    subject_name = input("Enter subject name: ").strip().upper()

    if subject_name not in subjects:
            print("Entered subject does not exist")
            return

    if subjects[subject_name]["leaves_taken"] > 0:
        subjects[subject_name]["leaves_taken"] -= 1
    else:
        print("You have no absences recorded in this subject")
        return

    leaves_remaining = subjects[subject_name]["max_leaves"] - subjects[subject_name]["leaves_taken"]
    
    print("Absence successfully undone")

    if leaves_remaining > 0:
        print(f"You can take {leaves_remaining} more leaves in this subject")
    elif leaves_remaining == 0:
        print("You have reached the maximum number of leaves")
    else:
        print(f"You have exceeded the leave limit by {abs(leaves_remaining)}")

def edit_subject(subjects):
    
    if not subjects:
        print("No subjects have been added")
        return

    subject_name = input("Enter subject name to which changes has to be made: ").strip().upper()

    if subject_name not in subjects:
        print("Entered subject does not exist")
        return

    while True:

        print("=" * 5 + " EDIT SUBJECT " + "=" * 5)
        print("1. Change Subject Name")
        print("2. Change Maximum Allowed Leaves")
        print("3. Change Leaves Taken")
        print("4. Go Back")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter a number from 1 to 4")
            continue

        if choice == 1:

            while True:
                
                new_subject_name = input("Enter the new subject name: ").strip().upper()

                if not new_subject_name:
                    print("Subject name cannot be empty")
                    continue

                if new_subject_name == subject_name:
                    print("Subject name is unchanged")
                    break

                if new_subject_name in subjects:
                    print("Subject already exists")
                    break

                subjects[new_subject_name] = subjects.pop(subject_name)

                subject_name = new_subject_name

                print("Subject name successfully updated")

                break

        elif choice == 2:

            while True:
                
                try:
                    new_max_leaves = int(input("Enter the new maximum number of leaves: "))
                except ValueError:
                    print("Enter a valid number")
                    continue

                if new_max_leaves < 0:
                    print("Maximum leaves cannot be negative")
                    continue

                subjects[subject_name]["max_leaves"] = new_max_leaves

                if new_max_leaves < subjects[subject_name]["leaves_taken"]:
                    print("Warning: You have exceeded the new leave limit")

                print("Maximum leaves has been successfully updated")

                break

        elif choice == 3:

            while True:

                try:
                    new_leaves_taken = int(input("Enter the new number of leaves taken: "))
                except ValueError:
                    print("Enter a valid number")
                    continue

                if new_leaves_taken < 0:
                    print("Leaves taken cannot be negative")
                    continue

                subjects[subject_name]["leaves_taken"] = new_leaves_taken

                if new_leaves_taken > subjects[subject_name]["max_leaves"]:
                    print("Warning: You have exceeded the leave limit")
                elif new_leaves_taken == subjects[subject_name]["max_leaves"]:
                    print("Warning: You have reached the leave limit")

                print("Leaves taken has been successfully changed")

                break

        elif choice == 4:
            break

        else:
            print("Enter a valid number from 1 to 4")

def delete_subject(subjects):

    if not subjects:
        print("No subjects have been added")
        return

    del_subject_name = input("Enter subject to be deleted: ").strip().upper()

    if del_subject_name not in subjects:
        print("The entered subject does not exist")
        return

    while True:
        confirmation = input(f"Are you sure you want to delete the subject {del_subject_name} (y/n): ").strip().lower()

        if confirmation == 'y':
            del subjects[del_subject_name]
            print("The subject has been deleted")
            break
        elif confirmation == 'n':
            print("Deletion cancelled")
            break
        else:
            print("Answer in y/n")
