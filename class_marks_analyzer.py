"""Class Marks Analyzer - Task 2 (Lists and Loops)."""

PASS_MARK = 50


def get_positive_int(prompt):
    """Keep asking until the user enters a whole number greater than zero."""
    while True:
        entry = input(prompt).strip()
        if entry.isdigit() and int(entry) > 0:
            return int(entry)
        print("  Invalid input: enter a whole number greater than 0.")


def get_valid_mark(student_name):
    """Keep asking until a mark between 0 and 100 is entered for the student."""
    while True:
        entry = input(f"  Marks for {student_name} (0-100): ").strip()
        try:
            mark = float(entry)
        except ValueError:
            print("  Invalid input: please enter a number.")
            continue
        if 0 <= mark <= 100:
            return mark
        print("  Invalid marks: value must be between 0 and 100.")


def find_students_with_mark(names, marks, target):
    """Return the list of names of students whose mark equals the target."""
    matches = []
    for i in range(len(marks)):
        if marks[i] == target:
            matches.append(names[i])
    return matches


def count_pass_fail(marks):
    """Return a (passed, failed) count based on the pass mark of 50."""
    passed = 0
    for mark in marks:
        if mark >= PASS_MARK:
            passed += 1
    return passed, len(marks) - passed


def main():
    """Read class data, then display the full class analysis."""
    print("=== Class Marks Analyzer ===\n")
    student_names = []
    student_marks = []

    count = get_positive_int("How many students are in the class? ")

    for i in range(1, count + 1):
        name = input(f"\nEnter name of student {i}: ").strip().title()
        if name == "":
            name = f"Student {i}"  # fallback for blank names
        mark = get_valid_mark(name)
        student_names.append(name)
        student_marks.append(mark)

    # Core statistics using built-in list functions
    average = sum(student_marks) / len(student_marks)
    highest = max(student_marks)
    lowest = min(student_marks)
    passed, failed = count_pass_fail(student_marks)

    print("\n" + "=" * 46)
    print(f"{'CLASS ANALYSIS REPORT':^46}")
    print("=" * 46)
    print(f"Total students : {len(student_marks)}")
    print(f"Class average : {average:.2f}")
    print(f"Highest marks : {highest:.2f} -> {', '.join(find_students_with_mark(student_names, student_marks, highest))}")
    print(f"Lowest marks  : {lowest:.2f} -> {', '.join(find_students_with_mark(student_names, student_marks, lowest))}")
    print(f"Passing (>= {PASS_MARK}) : {passed}")
    print(f"Failing (< {PASS_MARK})  : {failed}")

    print("\nStudents above class average:")
    found_any = False
    for i in range(len(student_marks)):
        if student_marks[i] > average:
            print(f"  - {student_names[i]}: {student_marks[i]:.2f}")
            found_any = True
    if not found_any:
        print("  None (all students scored at or below the average).")

    # Pair names with marks, then sort by marks from highest to lowest
    ranking = sorted(zip(student_marks, student_names), reverse=True)
    print("\nMarks sorted from highest to lowest:")
    for position, (mark, name) in enumerate(ranking, start=1):
        print(f"  {position}. {name:<15} {mark:>6.2f}")
    print("=" * 46)


if __name__ == "__main__":
    main()
