
# ==========================================
# STUDENT GRADE ANALYZER USING PYTHON
# Week 1 Internship Project
# ==========================================

def get_marks(subject):
    """Accept and validate marks for each subject."""

    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")


def calculate_grade(average, passed):
    """Calculate the student's grade."""

    if not passed:
        return "F"
    elif average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "E"


def analyze_student():

    print("\n===================================")
    print("      STUDENT GRADE ANALYZER")
    print("===================================")

    # Student details
    name = input("Enter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    # List of subjects
    subjects = ["Python", "Mathematics", "English",
                "Science", "Computer Science"]

    # Dictionary to store marks
    student_marks = {}

    # Taking marks using a loop
    for subject in subjects:
        student_marks[subject] = get_marks(subject)

    # Calculating total and average
    total = sum(student_marks.values())
    average = total / len(subjects)

    # Checking pass or fail
    passed = all(mark >= 35 for mark in student_marks.values())

    # Calculating grade
    grade = calculate_grade(average, passed)

    # Performance report
    print("\n===================================")
    print("       STUDENT PERFORMANCE REPORT")
    print("===================================")

    print("Student Name:", name)

    for subject, mark in student_marks.items():
        print(f"{subject}: {mark}/100")

    print("-----------------------------------")
    print(f"Total Marks: {total}/500")
    print(f"Average: {average:.2f}%")
    print("Grade:", grade)

    if passed:
        print("Result: PASS")
    else:
        print("Result: FAIL")

    print("===================================")

    # Additional performance feedback
    if average >= 90 and passed:
        print("Excellent performance! Keep it up!")
    elif average >= 75 and passed:
        print("Very good performance!")
    elif passed:
        print("Good effort! Keep improving!")
    else:
        print("You need more practice. Don't give up!")

    print("Thank you for using Student Grade Analyzer!")


# Main program
if __name__ == "__main__":
    analyze_student()
