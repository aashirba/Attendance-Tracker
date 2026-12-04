import attendance as at
import storage as st

program = True

subjects = st.load_data()

while program:
    print("\n===== ATTENDANCE TRACKER =====")
    print("1. Add Subject")
    print("2. Mark Absence")
    print("3. View Attendance")
    print("4. Undo Absence")
    print("5. Edit Subject")
    print("6. Delete Subject")
    print("7. Exit")
    
    try:
        choice = int(input("\nEnter Your Choice: "))
    except ValueError:
        print("Enter a number from 1 to 7")
        continue

    if choice == 1:
        at.add_subject(subjects)
        st.save_data(subjects)
    elif choice == 2:
        at.mark_absence(subjects)
        st.save_data(subjects)
    elif choice == 3:
        at.view_attendance(subjects)
    elif choice == 4:
        at.undo_absence(subjects)
        st.save_data(subjects)
    elif choice == 5:
        at.edit_subject(subjects)
        st.save_data(subjects)
    elif choice == 6:
        at.delete_subject(subjects)
        st.save_data(subjects)
    elif choice == 7:
        program = False
    else:
        print("Enter a valid number from 1 to 7")