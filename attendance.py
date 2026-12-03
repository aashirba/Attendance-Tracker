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
    print("Marking Absence")

def view_attendance(subjects):
    print("Viewing Attendance")

def undo_absence(subjects):
    print("Undo Absence")

def edit_subject(subjects):
    print("Editing Subject")

def delete_subject(subjects):
    print("Deleting Subject")
