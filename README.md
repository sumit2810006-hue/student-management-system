# Student Record Management System

A menu-driven Python program to manage student academic records during a single program session.
Built as the project for **Python Lab (CS 393)**, Dr. B. C. Roy Engineering College Durgapur.

## Features

- Add a student (roll number, name, department, semester) with subject-wise marks
- Automatic calculation of total, average and percentage
- Automatic grade assignment from predefined percentage ranges
- Search a student by roll number
- Modify (name, department, semester, marks) or remove a student record
- Display all student records in a table
- Find the students with the highest and lowest percentage
- Display students department-wise
- Class performance summary (class average, pass/fail count, grade distribution)
- Input validation for every entry (no crashes on wrong input)

## Grading Scheme

| Percentage | Grade | Remark      |
|------------|-------|-------------|
| 90 and above | O   | Outstanding |
| 80 – 89.99   | E   | Excellent   |
| 70 – 79.99   | A   | Very Good   |
| 60 – 69.99   | B   | Good        |
| 50 – 59.99   | C   | Average     |
| 40 – 49.99   | D   | Pass        |
| Below 40     | F   | Fail        |

## How to Run

Requirements: Python 3.8 or later. No external libraries needed.

```bash
git clone https://github.com/<your-username>/student-record-management-system.git
cd student-record-management-system
python student_record_system.py
```

Then choose an option from the menu (0–9).

## Sample Session

```
Enter your choice: 1
  Roll number: CSE101
  Name: Amit Das
  Department: CSE
  Semester (1-8): 3
  Number of subjects: 3
  ...
  Total      : 265 / 300
  Average    : 88.33
  Percentage : 88.33%
  Grade      : E (Excellent)
```

## Project Structure

```
student-record-management-system/
├── student_record_system.py   # complete source code
├── README.md                  # this file
├── .gitignore
└── screenshots/               # add your output screenshots here
```

## Note

Data is stored in memory (a Python dictionary), so records last only for the current run,
as required by the problem statement.
