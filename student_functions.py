import csv
from file_handler import save_students


# Calculate student grade
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"


# Validate roll number
def get_valid_roll_no(students):
    while True:
        roll_no = input("Enter Roll Number: ").strip()
        if not roll_no:
            print("Roll number cannot be empty.")
            continue

        duplicate = False
        for student in students:
            if student["roll_no"] == roll_no:
                duplicate = True
                break

        if duplicate:
            print("Roll number already exists! Try another.")
        else:
            return roll_no


# Validate student name
def get_valid_name():
    while True:
        name = input("Enter Student Name: ").strip()
        if not name:
            print("Name cannot be empty.")
        elif not all(char.isalpha() or char.isspace() for char in name):
            print("Name must contain only letters and spaces.")
        else:
            return name


# Validate branch
def get_valid_branch():
    while True:
        branch = input("Enter Branch: ").strip()
        if not branch:
            print("Branch cannot be empty.")
        else:
            return branch


# Validate marks
def get_valid_marks():
    while True:
        try:
            marks = float(input("Enter Marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter valid numeric marks.")


# Add student
def add_student(students):
    print("\n========== ADD STUDENT ==========")
    roll_no = get_valid_roll_no(students)
    name = get_valid_name()
    branch = get_valid_branch()
    marks = get_valid_marks()

    student = {
        "roll_no": roll_no,
        "name": name,
        "branch": branch,
        "marks": marks
    }

    students.append(student)
    save_students(students)
    print("\nStudent added successfully!")


# View all students
def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n========== STUDENT RECORDS ==========")
    for student in students:
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))
        print("-------------------------------------")


# Search student
def search_student(students):
    roll_no = input("Enter Roll Number to search: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent Found!")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Branch:", student["branch"])
            print("Marks:", student["marks"])
            print("Grade:", calculate_grade(student["marks"]))
            return

    print("Student not found.")


# Search students by name
def search_student_by_name(students):
    name = input("Enter Student Name to search: ").strip().lower()

    if not name:
        print("Please enter a student name.")
        return

    found = False
    for student in students:
        if name in student["name"].lower():
            print("\nStudent Found!")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Branch:", student["branch"])
            print("Marks:", student["marks"])
            print("Grade:", calculate_grade(student["marks"]))
            print("--------------------------------")
            found = True

    if not found:
        print("Student not found.")


# Update student details
def update_student(students):
    roll_no = input("Enter Roll Number to update: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nCurrent Student Details:")
            print(student)

            new_name = input(
                "Enter new name (press Enter to keep current): "
            ).strip()

            new_branch = input(
                "Enter new branch (press Enter to keep current): "
            ).strip()

            new_marks = input(
                "Enter new marks (press Enter to keep current): "
            ).strip()

            if new_marks:
                try:
                    marks = float(new_marks)
                    if not 0 <= marks <= 100:
                        print("Marks must be between 0 and 100.")
                        return
                except ValueError:
                    print("Please enter valid numeric marks.")
                    return

                student["marks"] = marks

            if new_name:
                student["name"] = new_name

            if new_branch:
                student["branch"] = new_branch

            save_students(students)
            print("Student updated successfully!")
            return

    print("Student not found.")


# Delete student
def delete_student(students):
    roll_no = input("Enter Roll Number to delete: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# Calculate class statistics
def class_statistics(students):
    if not students:
        print("No student records available.")
        return

    marks_list = [student["marks"] for student in students]
    total_students = len(students)
    average_marks = sum(marks_list) / total_students
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)

    print("\n========== CLASS STATISTICS ==========")
    print("Total Students:", total_students)
    print("Average Marks:", round(average_marks, 2))
    print("Highest Marks:", highest_marks)
    print("Lowest Marks:", lowest_marks)
    print("======================================")


# Export student records to CSV
def export_students_csv(students):
    if not students:
        print("No student records available to export.")
        return

    try:
        with open("students.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Roll Number", "Name", "Branch", "Marks", "Grade"
            ])

            for student in students:
                writer.writerow([
                    student["roll_no"],
                    student["name"],
                    student["branch"],
                    student["marks"],
                    calculate_grade(student["marks"])
                ])

        print("Student records exported successfully!")
        print("File created: students.csv")

    except OSError:
        print("Error: Unable to export student records.")


# Rank students (equal marks get equal rank)
def rank_students(students):
    if not students:
        print("No student records available.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["marks"],
        reverse=True
    )

    print("\n========== STUDENT RANK LIST ==========")
    previous_marks = None
    current_rank = 0

    for position, student in enumerate(sorted_students, start=1):
        marks = student["marks"]

        if marks != previous_marks:
            current_rank = position

        print("Rank:", current_rank)
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Marks:", marks)
        print("Grade:", calculate_grade(marks))
        print("--------------------------------------")
        previous_marks = marks


# Filter students by branch
def filter_students_by_branch(students):
    if not students:
        print("No student records available.")
        return

    branch = input("Enter Branch to filter: ").strip().lower()

    if not branch:
        print("Please enter a branch.")
        return

    found = False
    print("\n========== STUDENTS BY BRANCH ==========")

    for student in students:
        if student["branch"].lower() == branch:
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Branch:", student["branch"])
            print("Marks:", student["marks"])
            print("Grade:", calculate_grade(student["marks"]))
            print("---------------------------------------")
            found = True

    if not found:
        print("No students found in this branch.")


# Calculate pass and fail statistics
def pass_fail_statistics(students):
    if not students:
        print("No student records available.")
        return

    total_students = len(students)
    passed_students = 0
    failed_students = 0

    for student in students:
        if student["marks"] >= 50:
            passed_students += 1
        else:
            failed_students += 1

    pass_percentage = (passed_students / total_students) * 100
    fail_percentage = (failed_students / total_students) * 100

    print("\n========== PASS AND FAIL REPORT ==========")
    print("Total Students:", total_students)
    print("Passed Students:", passed_students)
    print("Failed Students:", failed_students)
    print("Pass Percentage:", round(pass_percentage, 2), "%")
    print("Fail Percentage:", round(fail_percentage, 2), "%")
    print("==========================================")

    # Generate complete student performance report
def generate_performance_report(students):
    if not students:
        print("\nNo student records available.")
        return

    total_students = len(students)
    marks_list = [student["marks"] for student in students]
    average_marks = sum(marks_list) / total_students
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)

    passed_students = [
        student for student in students
        if student["marks"] >= 50
    ]

    failed_students = [
        student for student in students
        if student["marks"] < 50
    ]

    pass_percentage = (len(passed_students) / total_students) * 100
    fail_percentage = (len(failed_students) / total_students) * 100

    top_student = max(
        students,
        key=lambda student: student["marks"]
    )

    grade_distribution = {}
    for student in students:
        grade = calculate_grade(student["marks"])
        if grade in grade_distribution:
            grade_distribution[grade] += 1
        else:
            grade_distribution[grade] = 1

    print("\n========== STUDENT PERFORMANCE REPORT ==========")
    print("Total Students:", total_students)
    print("Class Average:", round(average_marks, 2))
    print("Highest Marks:", highest_marks)
    print("Lowest Marks:", lowest_marks)

    print("\n----- Pass and Fail Report -----")
    print("Passed Students:", len(passed_students))
    print("Failed Students:", len(failed_students))
    print("Pass Percentage:", round(pass_percentage, 2), "%")
    print("Fail Percentage:", round(fail_percentage, 2), "%")

    print("\n----- Grade Distribution -----")
    for grade, count in grade_distribution.items():
        print(grade, ":", count, "students")

    print("\n----- Top Performing Student -----")
    print("Name:", top_student["name"])
    print("Roll Number:", top_student["roll_no"])
    print("Branch:", top_student["branch"])
    print("Marks:", top_student["marks"])
    print("\n================================================")


# Export performance report to a text file
def export_performance_report(students):
    if not students:
        print("No student records available.")
        return

    total_students = len(students)
    marks_list = [student["marks"] for student in students]
    average_marks = sum(marks_list) / total_students
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)

    passed_students = [
        student for student in students
        if student["marks"] >= 50
    ]

    failed_students = [
        student for student in students
        if student["marks"] < 50
    ]

    pass_percentage = len(passed_students) / total_students * 100
    fail_percentage = len(failed_students) / total_students * 100

    top_student = max(
        students,
        key=lambda student: student["marks"]
    )

    grade_distribution = {}
    for student in students:
        grade = calculate_grade(student["marks"])
        grade_distribution[grade] = grade_distribution.get(grade, 0) + 1

    report = []
    report.append("========== STUDENT PERFORMANCE REPORT ==========")
    report.append(f"Total Students: {total_students}")
    report.append(f"Class Average: {average_marks:.2f}")
    report.append(f"Highest Marks: {highest_marks}")
    report.append(f"Lowest Marks: {lowest_marks}")

    report.append("\n----- Pass and Fail Report -----")
    report.append(f"Passed Students: {len(passed_students)}")
    report.append(f"Failed Students: {len(failed_students)}")
    report.append(f"Pass Percentage: {pass_percentage:.2f}%")
    report.append(f"Fail Percentage: {fail_percentage:.2f}%")

    report.append("\n----- Grade Distribution -----")
    for grade, count in grade_distribution.items():
        report.append(f"{grade}: {count} students")

    report.append("\n----- Top Performing Student -----")
    report.append(f"Name: {top_student['name']}")
    report.append(f"Roll Number: {top_student['roll_no']}")
    report.append(f"Branch: {top_student['branch']}")
    report.append(f"Marks: {top_student['marks']}")
    report.append("\n================================================")

    try:
        with open(
            "student_performance_report.txt",
            "w",
            encoding="utf-8"
        ) as file:
            file.write("\n".join(report))

        print("Performance report exported successfully!")
        print("File created: student_performance_report.txt")

    except OSError:
        print("Error: Unable to create performance report.")


# Compare student performance with class average
def compare_student_performance(students):
    if not students:
        print("No student records available.")
        return

    total_marks = sum(student["marks"] for student in students)
    average_marks = total_marks / len(students)

    print("\n========== STUDENT PERFORMANCE COMPARISON ==========")
    print("Class Average:", round(average_marks, 2))

    for student in students:
        marks = student["marks"]
        print("\nName:", student["name"])
        print("Roll Number:", student["roll_no"])
        print("Marks:", marks)

        if marks > average_marks:
            print("Performance: Above Average")
        elif marks < average_marks:
            print("Performance: Below Average")
        else:
            print("Performance: Equal to Average")

        difference = marks - average_marks
        print("Difference from Average:", round(difference, 2))

    print("\n=====================================================")


# Generate student merit list
def generate_merit_list(students):
    if not students:
        print("No student records available.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["marks"],
        reverse=True
    )

    print("\n========== STUDENT MERIT LIST ==========")
    previous_marks = None
    current_rank = 0

    for position, student in enumerate(sorted_students, start=1):
        marks = student["marks"]

        if marks != previous_marks:
            current_rank = position

        print("\nRank:", current_rank)
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", marks)
        print("Grade:", calculate_grade(marks))
        print("---------------------------------------")
        previous_marks = marks

    print("\n========================================")


# Generate branch-wise performance report
def branch_wise_performance(students):
    if not students:
        print("No student records available.")
        return

    branch_data = {}
    for student in students:
        branch = student["branch"].upper()
        if branch not in branch_data:
            branch_data[branch] = []
        branch_data[branch].append(student)

    print("\n========== BRANCH-WISE PERFORMANCE ==========")

    for branch, branch_students in branch_data.items():
        marks_list = [
            student["marks"] for student in branch_students
        ]

        total_students = len(branch_students)
        average_marks = sum(marks_list) / total_students
        highest_marks = max(marks_list)
        lowest_marks = min(marks_list)

        print("\nBranch:", branch)
        print("Total Students:", total_students)
        print("Average Marks:", round(average_marks, 2))
        print("Highest Marks:", highest_marks)
        print("Lowest Marks:", lowest_marks)
        print("---------------------------------------------")

    print("\n=============================================")


# Search students by marks range
def search_students_by_marks_range(students):
    if not students:
        print("No student records available.")
        return

    try:
        minimum_marks = float(input("Enter minimum marks: "))
        maximum_marks = float(input("Enter maximum marks: "))

        if not (0 <= minimum_marks <= 100):
            print("Minimum marks must be between 0 and 100.")
            return

        if not (0 <= maximum_marks <= 100):
            print("Maximum marks must be between 0 and 100.")
            return

        if minimum_marks > maximum_marks:
            print("Minimum marks cannot exceed maximum marks.")
            return

    except ValueError:
        print("Please enter valid numeric marks.")
        return

    found_students = [
        student for student in students
        if minimum_marks <= student["marks"] <= maximum_marks
    ]

    print("\n========== STUDENTS BY MARKS RANGE ==========")

    if not found_students:
        print("No students found in this marks range.")
        return

    for student in found_students:
        print("\nRoll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))
        print("---------------------------------------------")

    print("Total Students Found:", len(found_students))
    print("=============================================")

    # Search students by grade
def search_students_by_grade(students):
    if not students:
        print("No student records available.")
        return

    grade = input(
        "Enter grade to search (A+, A, B, C, D, Fail): "
    ).strip().upper()

    valid_grades = ["A+", "A", "B", "C", "D", "FAIL"]

    if grade not in valid_grades:
        print("Invalid grade!")
        return

    found_students = []

    for student in students:
        student_grade = calculate_grade(student["marks"])
        if student_grade.upper() == grade:
            found_students.append(student)

    if found_students:
        print("\nStudents with grade", grade)
        for student in found_students:
            print("-------------------------")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Branch:", student["branch"])
            print("Marks:", student["marks"])
            print("Grade:", calculate_grade(student["marks"]))
    else:
        print("No students found with grade", grade)


# Sort students by name
def sort_students_by_name(students):
    if not students:
        print("No student records available.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["name"].lower()
    )

    print("\n========== STUDENTS IN ALPHABETICAL ORDER ==========")

    for student in sorted_students:
        print("--------------------------------")
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))


# Sort students by marks
def sort_students_by_marks(students):
    if not students:
        print("No student records available.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["marks"],
        reverse=True
    )

    print("\n========== STUDENTS SORTED BY MARKS ==========")

    for student in sorted_students:
        print("--------------------------------")
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))


# Grade-wise statistics
def grade_wise_statistics(students):
    if not students:
        print("No student records available.")
        return

    grade_counts = {
        "A+": 0,
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "Fail": 0
    }

    for student in students:
        grade = calculate_grade(student["marks"])
        grade_counts[grade] += 1

    print("\n========== GRADE-WISE STATISTICS ==========")
    print("Total Students:", len(students))

    for grade, count in grade_counts.items():
        percentage = (count / len(students)) * 100
        print("--------------------------------")
        print("Grade:", grade)
        print("Number of Students:", count)
        print("Percentage:", round(percentage, 2), "%")


# Display top three students
def display_top_three_students(students):
    if not students:
        print("No student records available.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["marks"],
        reverse=True
    )

    top_students = sorted_students[:3]
    print("\n========== TOP 3 STUDENTS ==========")

    for rank, student in enumerate(top_students, start=1):
        print("--------------------------------")
        print("Rank:", rank)
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))

    print("--------------------------------")
    print("Total Students Displayed:", len(top_students))


# Display bottom three students
def display_bottom_three_students(students):
    if not students:
        print("No student records available.")
        return

    sorted_students = sorted(
        students,
        key=lambda student: student["marks"]
    )

    bottom_students = sorted_students[:3]
    print("\n========== BOTTOM 3 STUDENTS ==========")

    for rank, student in enumerate(bottom_students, start=1):
        print("--------------------------------")
        print("Rank:", rank)
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))

    print("--------------------------------")
    print("Total Students Displayed:", len(bottom_students))


# Branch-wise pass/fail statistics
def branch_wise_pass_fail_statistics(students):
    if not students:
        print("No student records available.")
        return

    branch_data = {}

    for student in students:
        branch = student["branch"]

        if branch not in branch_data:
            branch_data[branch] = {
                "total": 0,
                "passed": 0,
                "failed": 0
            }

        branch_data[branch]["total"] += 1

        if student["marks"] >= 50:
            branch_data[branch]["passed"] += 1
        else:
            branch_data[branch]["failed"] += 1

    print("\n========== BRANCH-WISE PASS/FAIL STATISTICS ==========")

    for branch, data in branch_data.items():
        total = data["total"]
        passed = data["passed"]
        failed = data["failed"]

        pass_percentage = (passed / total) * 100
        fail_percentage = (failed / total) * 100

        print("--------------------------------")
        print("Branch:", branch)
        print("Total Students:", total)
        print("Passed:", passed)
        print("Failed:", failed)
        print("Pass Percentage:", round(pass_percentage, 2), "%")
        print("Fail Percentage:", round(fail_percentage, 2), "%")


# Search students above class average
def search_students_above_average(students):
    if not students:
        print("No student records available.")
        return

    total_marks = sum(student["marks"] for student in students)
    average_marks = total_marks / len(students)

    print("\n========== STUDENTS ABOVE CLASS AVERAGE ==========")
    print("Class Average:", round(average_marks, 2))

    found_students = []

    for student in students:
        if student["marks"] > average_marks:
            found_students.append(student)

    if not found_students:
        print("No students scored above the class average.")
        return

    for student in found_students:
        print("--------------------------------")
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))

    print("--------------------------------")
    print("Total Students Above Average:", len(found_students))


# Search students below class average
def search_students_below_average(students):
    if not students:
        print("No student records available.")
        return

    total_marks = sum(student["marks"] for student in students)
    average_marks = total_marks / len(students)

    print("\n========== STUDENTS BELOW CLASS AVERAGE ==========")
    print("Class Average:", round(average_marks, 2))

    found_students = []

    for student in students:
        if student["marks"] < average_marks:
            found_students.append(student)

    if not found_students:
        print("No students scored below the class average.")
        return

    for student in found_students:
        print("--------------------------------")
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"])
        print("Grade:", calculate_grade(student["marks"]))

    print("--------------------------------")
    print("Total Students Below Average:", len(found_students))


# Calculate student performance percentage
def calculate_student_percentage(students):
    if not students:
        print("No student records available.")
        return

    print("\n========== STUDENT PERFORMANCE PERCENTAGE ==========")

    for student in students:
        maximum_marks = 100
        percentage = (student["marks"] / maximum_marks) * 100

        print("--------------------------------")
        print("Roll Number:", student["roll_no"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])
        print("Marks:", student["marks"], "/", maximum_marks)
        print("Percentage:", round(percentage, 2), "%")
        print("Grade:", calculate_grade(student["marks"]))