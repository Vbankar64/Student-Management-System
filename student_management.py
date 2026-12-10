from file_handler import load_students
from student_functions import *


# Main program
def main():
    students = load_students()

    while True:
        print("\n======================================")
        print("       STUDENT MANAGEMENT SYSTEM")
        print("======================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Update Student")
        print("6. Class Statistics")
        print("7. Export Students to CSV")
        print("8. View Student Rank List")
        print("9. Search Student by Name")
        print("10. Filter Students by Branch")
        print("11. Pass and Fail Statistics")
        print("12. Generate Performance Report")
        print("13. Export Performance Report to TXT")
        print("14. Compare Student Performance")
        print("15. Generate Student Merit List")
        print("16. Branch-Wise Performance Report")
        print("17. Search Students by Marks Range")
        print("18. Search Students by Grade")
        print("19. Sort Students by Name")
        print("20. Sort Students by Marks")
        print("21. Grade-Wise Statistics")
        print("22. Display Top 3 Students")
        print("23. Display Bottom 3 Students")
        print("24. Branch-Wise Pass/Fail Statistics")
        print("25. Search Students Above Class Average")
        print("26. Search Students Below Class Average")
        print("27. Calculate Student Performance Percentage")
        print("28. Exit")
        print("======================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            update_student(students)

        elif choice == "6":
            class_statistics(students)

        elif choice == "7":
            export_students_csv(students)

        elif choice == "8":
            rank_students(students)

        elif choice == "9":
            search_student_by_name(students)

        elif choice == "10":
            filter_students_by_branch(students)

        elif choice == "11":
            pass_fail_statistics(students)

        elif choice == "12":
            generate_performance_report(students)

        elif choice == "13":
            export_performance_report(students)

        elif choice == "14":
            compare_student_performance(students)

        elif choice == "15":
            generate_merit_list(students)

        elif choice == "16":
            branch_wise_performance(students)

        elif choice == "17":
            search_students_by_marks_range(students)

        elif choice == "18":
            search_students_by_grade(students)

        elif choice == "19":
            sort_students_by_name(students)

        elif choice == "20":
            sort_students_by_marks(students)

        elif choice == "21":
            grade_wise_statistics(students)

        elif choice == "22":
            display_top_three_students(students)

        elif choice == "23":
            display_bottom_three_students(students)

        elif choice == "24":
            branch_wise_pass_fail_statistics(students)

        elif choice == "25":
            search_students_above_average(students)

        elif choice == "26":
            search_students_below_average(students)

        elif choice == "27":
            calculate_student_percentage(students)

        elif choice == "28":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


# Run program
if __name__ == "__main__":
    main()