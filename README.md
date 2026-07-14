# Student Management System

I build a simple console based Student Management System built in Python as part of the CodeVedX Python Programming Internship this is my first Program

## What it does

This program lets you manage student records right from the terminal — add new students, view all of them, update existing details, delete records, or search for a specific student. All data is saved in a `students.json` file so nothing is lost when you close the program.

## Features

- Add student (name, age, branch, CGPA)
- View all students in a clean tabular format
- Update any student's details
- Delete a student record (with confirmation)
- Search student by ID or name
- Input validation for age and CGPA
- Data persistence using JSON file storage

## How to run

1. Make sure Python 3 is installed on your system.
2. Clone this repo or download the file.
3. Run the script:
```
python student_management.py
```
4. Follow the on-screen menu to perform operations.

## File structure

```
student_management.py   -> main program
students.json            -> auto-created, stores student records
README.md                -> this file
```

## Sample menu

```
========= STUDENT MANAGEMENT SYSTEM =========
1. Add Student
2. View All Students
3. Update Student
4. Delete Student
5. Search Student
6. Exit
===============================================
```

## Tech used

- Python 3
- JSON (for file based storage)

## Future improvements

- Add sorting by CGPA/age
- Export records to CSV
- Add a simple GUI using Tkinter

---
Made as part of #codevedx internship task.
