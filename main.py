import json
subjects = ["Python", "Mathematics", "English",
            "Computer Science", "Physics"]

students = []
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


def load_students():
    global students

    try:
        with open("students.json", "r") as file:
            students = json.load(file)

    except FileNotFoundError:
        students = []

def get_marks(subject):
    while True:
        try:
            mark = int(input("Enter " + subject + " marks (0-100): "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def display_student(student):
    print("\n===== STUDENT REPORT =====")
    print("Name:", student["name"])
    print("Register Number:", student["register_number"])

    print("\nSubject-wise Marks:")

    for subject, mark in student["marks"].items():
        status = "PASS" if mark >= 35 else "FAIL"
        print(subject, ":", mark, "-", status)

    print("\nTotal Marks:", student["total"], "/ 500")
    print("Average:", round(student["average"], 2), "%")
    print("Grade:", student["grade"])
    print("Result:", student["result"])
    print("Remarks:", student["remarks"])


def add_student():
    print("\n===== ADD STUDENT =====")

    name = input("Enter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    register_number = input("Enter register number: ").strip()

    while not register_number:
        print("Register number cannot be empty.")
        register_number = input("Enter register number: ").strip()

    for student in students:
        if student["register_number"] == register_number:
            print("This register number already exists!")
            return

    marks = {}

    for subject in subjects:
        marks[subject] = get_marks(subject)

    total = sum(marks.values())
    average = total / len(subjects)

    if average >= 90:
        grade = "A"
    elif average >= 80:
        grade = "B"
    elif average >= 70:
        grade = "C"
    elif average >= 60:
        grade = "D"
    elif average >= 50:
        grade = "E"
    else:
        grade = "F"

    if all(mark >= 35 for mark in marks.values()):
        result = "PASS"
    else:
        result = "FAIL"

    if result == "FAIL":
        remarks = "Needs Improvement"
    elif average >= 90:
        remarks = "Excellent"
    elif average >= 80:
        remarks = "Very Good"
    elif average >= 70:
        remarks = "Good"
    elif average >= 50:
        remarks = "Average"
    else:
        remarks = "Needs Improvement"

    student = {
        "name": name,
        "register_number": register_number,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade,
        "result": result,
        "remarks": remarks
    }

    students.append(student)

save_students()

print("\nStudent added successfully!")

def view_all_students():
    print("\n===== ALL STUDENT REPORTS =====")

    if not students:
        print("No student records available.")
        return

    for student in students:
        display_student(student)


def search_student():
    print("\n===== SEARCH STUDENT =====")

    register_number = input("Enter register number: ").strip()

    for student in students:
        if student["register_number"] == register_number:
            display_student(student)
            return

    print("Student not found!")



def class_summary():
    print("\n===== CLASS PERFORMANCE SUMMARY =====")

    if not students:
        print("No student records available.")
        return

    total_students = len(students)

    passed_students = sum(
        1 for student in students if student["result"] == "PASS"
    )

    failed_students = total_students - passed_students

    class_average = sum(
        student["average"] for student in students
    ) / total_students

    highest_student = max(students, key=lambda s: s["total"])
    lowest_student = min(students, key=lambda s: s["total"])

    print("\n--- Overall Performance ---")
    print("Total Students:", total_students)
    print("Passed Students:", passed_students)
    print("Failed Students:", failed_students)
    print("Class Average:", round(class_average, 2), "%")

    print("\n--- Highest Performer ---")
    print("Name:", highest_student["name"])
    print("Total Marks:", highest_student["total"], "/ 500")

    print("\n--- Lowest Performer ---")
    print("Name:", lowest_student["name"])
    print("Total Marks:", lowest_student["total"], "/ 500")

    print("\n--- Grade Distribution ---")

    for grade in ["A", "B", "C", "D", "E", "F"]:
        count = sum(
            1 for student in students if student["grade"] == grade
        )
        print("Grade", grade, ":", count, "students")

    print("\n--- Subject-wise Class Average ---")

    for subject in subjects:
        subject_total = sum(
            student["marks"][subject] for student in students
        )
        subject_average = subject_total / total_students

        print(subject, ":", round(subject_average, 2), "%")


def performance_chart():
    print("\n===== SUBJECT PERFORMANCE CHART =====")

    if not students:
        print("No student records available.")
        return

    for subject in subjects:
        total = sum(
            student["marks"][subject] for student in students
        )

        average = total / len(students)

        bars = "#" * int(average / 5)

        print(f"{subject:<18} | {bars} {average:.2f}%")


def main():
    load_students()

    while True:
        print("\n===== STUDENT GRADE ANALYZER =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. View Class Performance")
        print("5. View Performance Chart")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            view_all_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            class_summary()

        elif choice == "5":
            performance_chart()

        elif choice == "6":
            print("Thank you for using Student Grade Analyzer!")
            break

        else:
            print("Invalid choice! Please enter 1 to 6.")
if __name__ == "__main__":
    main()