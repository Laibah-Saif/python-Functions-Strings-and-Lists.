# Python Functions, Strings and Lists Assessment

## Project Overview
This repository contains two separate Python console programs that practise **functions, string manipulation, lists and loops**:

1. **Student Result Card Generator** (`result_card_generator.py`)
2. **Class Marks Analyzer** (`class_marks_analyzer.py`)

## Program Descriptions

### 1. Student Result Card Generator
Takes a student's name, roll number and marks in five subjects, validates everything, and prints a formatted result card showing name, roll number, all marks, total, percentage (2 decimals), letter grade and Pass/Fail status.

- Marks must be between 0 and 100 (re-asked until valid).
- Roll number must be digits only (`.isdigit()`).
- Name is cleaned with `.strip()` and `.title()`.
- If **any subject is below 40**, the final result is **Fail** (grade is also shown as Fail), whatever the percentage.

| Percentage | Grade |
|---|---|
| 90 and above | A+ |
| 80-89 | A |
| 70-79 | B |
| 60-69 | C |
| 50-59 | D |
| Below 50 | Fail |

### 2. Class Marks Analyzer
Reads the number of students, then each student's name and marks (validated 0-100), stored in two lists (`student_names`, `student_marks`) with `.append()`. It then displays:

- Class average
- Highest and lowest marks with the student name(s) (ties handled)
- Number of passing (>= 50) and failing (< 50) students
- Students above the class average
- Marks sorted from highest to lowest

## Concepts and Functions Used
- **Functions:** `def`, parameters, `return`, `main()` with `if __name__ == "__main__"`
- **Task 1 functions:** `get_valid_marks(subject)`, `calculate_percentage(total, max_total)`, `get_grade(percentage)`, `format_name(name)`, `get_valid_roll_number()`, `get_valid_name()`, `print_result_card(...)`
- **Task 2 functions:** `get_positive_int(prompt)`, `get_valid_mark(student_name)`, `find_students_with_mark(names, marks, target)`, `count_pass_fail(marks)`
- **Strings:** `.strip()`, `.title()`, `.isdigit()`, `.split()`, `.join()`, f-strings with alignment and `:.2f` formatting
- **Lists:** creating lists, `.append()`, `len()`, `sum()`, `max()`, `min()`, `sorted()`, `zip()`, `enumerate()`
- **Control flow:** `while True` validation loops, `for` loops, `if/elif/else`, `try/except ValueError`, `any()`

## How to Run
Requires Python 3.8+.

```bash
python result_card_generator.py
python class_marks_analyzer.py
```

## Sample Input and Output

### Result Card Generator
```text
Enter student name:   sara khan 
Enter roll number (digits only): abc
  Invalid roll number: digits only, no letters or symbols.
Enter roll number (digits only): 123
Enter marks for Subject 1 (0-100): 95
Enter marks for Subject 2 (0-100): 150
  Invalid marks: value must be between 0 and 100.
Enter marks for Subject 2 (0-100): 88
Enter marks for Subject 3 (0-100): 76
Enter marks for Subject 4 (0-100): 40
Enter marks for Subject 5 (0-100): 91

============================================
            STUDENT RESULT CARD
============================================
Name              : Sara Khan
Roll Number       : 123
--------------------------------------------
Subject                    Marks
--------------------------------------------
Subject 1                  95.00
Subject 2                  88.00
Subject 3                  76.00
Subject 4                  40.00
Subject 5                  91.00
--------------------------------------------
Total Obtained            390.00 / 500
Percentage                78.00%
Grade                          B
Final Status                Pass
============================================
```

Fail example (one subject below 40, overall 70%): Grade `Fail`, Final Status `Fail`.

### Class Marks Analyzer
```text
How many students are in the class? 4

Enter name of student 1: ali
  Marks for Ali (0-100): 85
Enter name of student 2: sara
  Marks for Sara (0-100): 92
Enter name of student 3: bilal
  Marks for Bilal (0-100): 40
Enter name of student 4: hina
  Marks for Hina (0-100): 92

==============================================
            CLASS ANALYSIS REPORT
==============================================
Total students : 4
Class average : 77.25
Highest marks : 92.00 -> Sara, Hina
Lowest marks  : 40.00 -> Bilal
Passing (>= 50) : 3
Failing (< 50)  : 1

Students above class average:
  - Ali: 85.00
  - Sara: 92.00
  - Hina: 92.00

Marks sorted from highest to lowest:
  1. Sara             92.00
  2. Hina             92.00
  3. Ali              85.00
  4. Bilal            40.00
==============================================
```

## Author
Username:Laibah-Saif
GitHub:https://github.com/Laibah-Saif
Gmail:laibahsaifdev@gmail.com