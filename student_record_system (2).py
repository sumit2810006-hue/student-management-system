"""
Student Record Management System
--------------------------------
A menu-driven Python program to manage student academic records
during a single program session (data is stored in memory only).

Python concepts used: dictionaries, lists, functions, loops,
conditionals, input validation, exception handling, string formatting.
"""

# All student records live here: {roll_no: {record dictionary}}
students = {}

# Grade table: (minimum percentage, grade, remark)
GRADE_TABLE = [
    (90, "O", "Outstanding"),
    (80, "E", "Excellent"),
    (70, "A", "Very Good"),
    (60, "B", "Good"),
    (50, "C", "Average"),
    (40, "D", "Pass"),
    (0, "F", "Fail"),
]


# ----------------------------------------------------------------------
# Input helpers
# ----------------------------------------------------------------------
def read_text(prompt):
    """Keep asking until the user enters a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  Input cannot be empty. Try again.")


def read_int(prompt, minimum=None, maximum=None):
    """Keep asking until the user enters a valid integer in range."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Value must be at most {maximum}.")
        else:
            return value


def read_float(prompt, minimum=None, maximum=None):
    """Keep asking until the user enters a valid number in range."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("  Please enter a valid number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Value must be at most {maximum}.")
        else:
            return value


# ----------------------------------------------------------------------
# Calculation functions
# ----------------------------------------------------------------------
def assign_grade(percentage):
    """Return (grade, remark) for a given percentage."""
    for minimum, grade, remark in GRADE_TABLE:
        if percentage >= minimum:
            return grade, remark
    return "F", "Fail"


def calculate_results(student):
    """Calculate total, average, percentage and grade for a student."""
    marks = student["marks"]
    total = sum(m["obtained"] for m in marks.values())
    maximum = sum(m["max"] for m in marks.values())
    count = len(marks)

    student["total"] = total
    student["max_total"] = maximum
    student["average"] = total / count if count else 0.0
    student["percentage"] = (total / maximum * 100) if maximum else 0.0
    student["grade"], student["remark"] = assign_grade(student["percentage"])


def enter_marks():
    """Read subject-wise marks and return them as a dictionary."""
    count = read_int("  Number of subjects: ", minimum=1, maximum=15)
    marks = {}
    for i in range(1, count + 1):
        name = read_text(f"  Subject {i} name: ").title()
        while name in marks:
            print("  Subject already entered. Use a different name.")
            name = read_text(f"  Subject {i} name: ").title()
        max_marks = read_float(f"  Maximum marks for {name}: ", minimum=1)
        obtained = read_float(
            f"  Marks obtained in {name}: ", minimum=0, maximum=max_marks
        )
        marks[name] = {"obtained": obtained, "max": max_marks}
    return marks


# ----------------------------------------------------------------------
# Display helpers
# ----------------------------------------------------------------------
def fmt(number):
    """Show whole numbers without a trailing .0"""
    return str(int(number)) if float(number).is_integer() else f"{number:.2f}"


def print_student(student):
    """Print full details of one student."""
    print("\n" + "=" * 52)
    print(f"  Roll No    : {student['roll']}")
    print(f"  Name       : {student['name']}")
    print(f"  Department : {student['dept']}")
    print(f"  Semester   : {student['sem']}")
    print("  " + "-" * 48)
    print(f"  {'Subject':<22}{'Obtained':>10}{'Maximum':>10}")
    for subject, m in student["marks"].items():
        print(f"  {subject:<22}{fmt(m['obtained']):>10}{fmt(m['max']):>10}")
    print("  " + "-" * 48)
    print(f"  Total      : {fmt(student['total'])} / {fmt(student['max_total'])}")
    print(f"  Average    : {student['average']:.2f}")
    print(f"  Percentage : {student['percentage']:.2f}%")
    print(f"  Grade      : {student['grade']} ({student['remark']})")
    print("=" * 52)


def print_table(student_list):
    """Print a compact table for a list of students."""
    header = (
        f"{'Roll':<8}{'Name':<20}{'Dept':<10}{'Sem':<5}"
        f"{'Total':>8}{'Avg':>8}{'%':>8}{'Grade':>7}"
    )
    print("\n" + header)
    print("-" * len(header))
    for s in student_list:
        print(
            f"{s['roll']:<8}{s['name'][:19]:<20}{s['dept'][:9]:<10}{s['sem']:<5}"
            f"{fmt(s['total']):>8}{s['average']:>8.2f}{s['percentage']:>8.2f}"
            f"{s['grade']:>7}"
        )


# ----------------------------------------------------------------------
# Menu operations
# ----------------------------------------------------------------------
def add_student():
    print("\n--- Add New Student ---")
    roll = read_text("  Roll number: ").upper()
    if roll in students:
        print("  A student with this roll number already exists.")
        return
    name = read_text("  Name: ").title()
    dept = read_text("  Department: ").upper()
    sem = read_int("  Semester (1-8): ", minimum=1, maximum=8)
    marks = enter_marks()

    student = {"roll": roll, "name": name, "dept": dept, "sem": sem, "marks": marks}
    calculate_results(student)
    students[roll] = student
    print("\n  Student added successfully!")
    print_student(student)


def search_student():
    print("\n--- Search Student ---")
    roll = read_text("  Enter roll number: ").upper()
    student = students.get(roll)
    if student:
        print_student(student)
    else:
        print("  No student found with that roll number.")


def modify_student():
    print("\n--- Modify Student ---")
    roll = read_text("  Enter roll number: ").upper()
    student = students.get(roll)
    if not student:
        print("  No student found with that roll number.")
        return

    print_student(student)
    print("  1. Name   2. Department   3. Semester   4. Re-enter all marks")
    print("  5. Update marks of one subject   0. Cancel")
    choice = read_int("  Choice: ", minimum=0, maximum=5)

    if choice == 0:
        print("  Cancelled.")
        return
    if choice == 1:
        student["name"] = read_text("  New name: ").title()
    elif choice == 2:
        student["dept"] = read_text("  New department: ").upper()
    elif choice == 3:
        student["sem"] = read_int("  New semester (1-8): ", minimum=1, maximum=8)
    elif choice == 4:
        student["marks"] = enter_marks()
    elif choice == 5:
        subject = read_text("  Subject name: ").title()
        if subject not in student["marks"]:
            print("  That subject does not exist for this student.")
            return
        max_marks = student["marks"][subject]["max"]
        student["marks"][subject]["obtained"] = read_float(
            f"  New marks (0-{fmt(max_marks)}): ", minimum=0, maximum=max_marks
        )

    calculate_results(student)
    print("\n  Record updated successfully!")
    print_student(student)


def remove_student():
    print("\n--- Remove Student ---")
    roll = read_text("  Enter roll number: ").upper()
    if roll not in students:
        print("  No student found with that roll number.")
        return
    confirm = input(f"  Delete {students[roll]['name']}? (y/n): ").strip().lower()
    if confirm == "y":
        del students[roll]
        print("  Record removed.")
    else:
        print("  Deletion cancelled.")


def display_all():
    print("\n--- All Student Records ---")
    if not students:
        print("  No records available.")
        return
    print_table(list(students.values()))
    print(f"\n  Total students: {len(students)}")


def highest_lowest():
    print("\n--- Highest and Lowest Percentage ---")
    if not students:
        print("  No records available.")
        return
    top = max(students.values(), key=lambda s: s["percentage"])
    low = min(students.values(), key=lambda s: s["percentage"])
    print(f"  Highest: {top['name']} (Roll {top['roll']}) - {top['percentage']:.2f}%")
    print(f"  Lowest : {low['name']} (Roll {low['roll']}) - {low['percentage']:.2f}%")


def departmentwise():
    print("\n--- Department-wise Students ---")
    if not students:
        print("  No records available.")
        return
    groups = {}
    for s in students.values():
        groups.setdefault(s["dept"], []).append(s)
    for dept in sorted(groups):
        print(f"\n  Department: {dept}  ({len(groups[dept])} student(s))")
        print_table(groups[dept])


def class_summary():
    print("\n--- Class Performance Summary ---")
    if not students:
        print("  No records available.")
        return
    all_students = list(students.values())
    n = len(all_students)
    class_avg = sum(s["percentage"] for s in all_students) / n
    passed = sum(1 for s in all_students if s["grade"] != "F")
    grade_count = {}
    for s in all_students:
        grade_count[s["grade"]] = grade_count.get(s["grade"], 0) + 1

    print(f"  Total students     : {n}")
    print(f"  Class average (%)  : {class_avg:.2f}")
    print(f"  Passed / Failed    : {passed} / {n - passed}")
    print(f"  Pass percentage    : {passed / n * 100:.2f}%")
    print("  Grade distribution :")
    for _, grade, remark in GRADE_TABLE:
        if grade in grade_count:
            print(f"    {grade} ({remark}): {grade_count[grade]}")


def show_grade_table():
    print("\n--- Grading Scheme ---")
    for minimum, grade, remark in GRADE_TABLE:
        print(f"  {minimum:>3}% and above : {grade} ({remark})")


# ----------------------------------------------------------------------
# Main menu
# ----------------------------------------------------------------------
MENU = """
==============================================
      STUDENT RECORD MANAGEMENT SYSTEM
==============================================
  1. Add student
  2. Search student by roll number
  3. Modify student record
  4. Remove student record
  5. Display all students
  6. Highest and lowest percentage
  7. Display students department-wise
  8. Class performance summary
  9. Show grading scheme
  0. Exit
----------------------------------------------"""


def main():
    actions = {
        1: add_student,
        2: search_student,
        3: modify_student,
        4: remove_student,
        5: display_all,
        6: highest_lowest,
        7: departmentwise,
        8: class_summary,
        9: show_grade_table,
    }
    while True:
        print(MENU)
        choice = read_int("Enter your choice: ", minimum=0, maximum=9)
        if choice == 0:
            print("\nThank you for using the system. Goodbye!")
            break
        actions[choice]()


if __name__ == "__main__":
    main()
