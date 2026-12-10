
import json
import os

FILE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "students.json"
)


# Load student records
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read student records.")
            return []

    return []


# Save student records
def save_students(students):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)

    except OSError:
        print("Error saving student records!")
