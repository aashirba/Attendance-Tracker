def add_subject(subjects):
    
    subject_name = input("Enter Subject Name: ").strip()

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

    subject_name = input("Enter Subject Name: ").strip()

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

    subject_name = input("Enter subject name: ").strip()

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
    print("Editing Subject")

def delete_subject(subjects):
    print("Deleting Subject")
