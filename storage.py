import json
import os

def save_data(subjects):

    os.makedirs("data", exist_ok=True)

    with open("data/attendance.json",'w') as file:
        json.dump(subjects, file, indent=4)

def load_data():

    try:
        with open("data/attendance.json",'r') as file:
            subjects = json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("Error: Attendance data is corrupted")
        raise SystemExit(1)

    return subjects