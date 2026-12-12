"""Student Result Card Generator - Task 1 (Functions and String Manipulation)."""

NUM_SUBJECTS = 5
MAX_MARKS_PER_SUBJECT = 100
SUBJECT_PASS_MARK = 40  # Any subject below this means the final result is Fail


def get_valid_marks(subject):
    """Keep asking until the user enters marks between 0 and 100 for the subject."""
    while True:
        entry = input(f"Enter marks for {subject} (0-100): ").strip()
        try:
            marks = float(entry)
        except ValueError:
            print("  Invalid input: please enter a number.")
            continue
        if 0 <= marks <= 100:
            return marks
        print("  Invalid marks: value must be between 0 and 100.")


def calculate_percentage(total, max_total):
    """Return the percentage obtained from total and maximum marks."""
    return (total / max_total) * 100


def get_grade(percentage):
    """Return the letter grade for a given percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    return "Fail"


def format_name(name):
    """Remove extra spaces from the name and convert it to Title Case."""
    cleaned = name.strip().title()
    return " ".join(cleaned.split())  # also collapses repeated inner spaces


def get_valid_roll_number():
    """Keep asking until the roll number contains digits only."""
    while True:
        roll = input("Enter roll number (digits only): ").strip()
        if roll.isdigit():
            return roll
        print("  Invalid roll number: digits only, no letters or symbols.")


def get_valid_name():
    """Keep asking until a non-empty name is entered, then clean it."""
    while True:
        name = format_name(input("Enter student name: "))
        if name:
            return name
        print("  Name cannot be empty.")


def print_result_card(name, roll, subjects, marks, total, percentage, grade, status):
    """Print the formatted result card using f-strings."""
    width = 44
    print("\n" + "=" * width)
    print(f"{'STUDENT RESULT CARD':^{width}}")
    print("=" * width)
    print(f"{'Name':<18}: {name}")
    print(f"{'Roll Number':<18}: {roll}")
    print("-" * width)
    print(f"{'Subject':<22}{'Marks':>10}")
    print("-" * width)
    for subject, mark in zip(subjects, marks):
        note = "  *below 40" if mark < SUBJECT_PASS_MARK else ""
        print(f"{subject:<22}{mark:>10.2f}{note}")
    print("-" * width)
    print(f"{'Total Obtained':<22}{total:>10.2f} / {NUM_SUBJECTS * MAX_MARKS_PER_SUBJECT}")
    print(f"{'Percentage':<22}{percentage:>9.2f}%")
    print(f"{'Grade':<22}{grade:>10}")
    print(f"{'Final Status':<22}{status:>10}")
    print("=" * width)


def main():
    """Collect student data, compute the result, and show the result card."""
    print("=== Student Result Card Generator ===\n")
    name = get_valid_name()
    roll = get_valid_roll_number()

    subjects = [f"Subject {i}" for i in range(1, NUM_SUBJECTS + 1)]
    marks = []
    for subject in subjects:
        marks.append(get_valid_marks(subject))  # store each validated mark

    total = sum(marks)
    percentage = calculate_percentage(total, NUM_SUBJECTS * MAX_MARKS_PER_SUBJECT)
    grade = get_grade(percentage)

    # Rule: any subject below 40 forces Fail regardless of overall percentage
    failed_a_subject = any(mark < SUBJECT_PASS_MARK for mark in marks)
    if failed_a_subject:
        grade = "Fail"
    status = "Fail" if grade == "Fail" else "Pass"

    print_result_card(name, roll, subjects, marks, total, percentage, grade, status)


if __name__ == "__main__":
    main()
