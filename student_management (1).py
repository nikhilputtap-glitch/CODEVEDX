"""
Student Management System
CodeVedX Python Programming Internship - Project 1

A simple console based app to manage student records.
Stores data in a JSON file so records stay saved even after the program closes.
"""

import json
import os

DATA_FILE = "students.json"


def load_students():
    # if file doesn't exist yet, just return empty list
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        return data
    except (json.JSONDecodeError, FileNotFoundError):
        print("Could not read the data file properly, starting fresh.")
        return []


def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=4)


def get_next_id(students):
    if not students:
        return 1
    return max(s["id"] for s in students) + 1


def add_student(students):
    print("\n--- Add New Student ---")
    name = input("Enter name: ").strip()

    if name == "":
        print("Name can't be empty!")
        return

    while True:
        age_input = input("Enter age: ").strip()
        try:
            age = int(age_input)
            break
        except ValueError:
            print("Please enter a valid number for age.")

    branch = input("Enter branch (eg. ECE, CSE): ").strip()

    while True:
        cgpa_input = input("Enter CGPA (0-10): ").strip()
        try:
            cgpa = float(cgpa_input)
            if 0 <= cgpa <= 10:
                break
            else:
                print("CGPA should be between 0 and 10.")
        except ValueError:
            print("Enter a valid number for CGPA.")

    new_student = {
        "id": get_next_id(students),
        "name": name,
        "age": age,
        "branch": branch,
        "cgpa": cgpa
    }

    students.append(new_student)
    save_students(students)
    print(f"Student added successfully! ID assigned: {new_student['id']}")


def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("No records found.")
        return

    # header
    print(f"{'ID':<5}{'Name':<20}{'Age':<6}{'Branch':<10}{'CGPA':<6}")
    print("-" * 47)
    for s in students:
        print(f"{s['id']:<5}{s['name']:<20}{s['age']:<6}{s['branch']:<10}{s['cgpa']:<6}")


def find_student_by_id(students, student_id):
    for s in students:
        if s["id"] == student_id:
            return s
    return None


def update_student(students):
    print("\n--- Update Student ---")
    if not students:
        print("No records to update.")
        return

    try:
        sid = int(input("Enter student ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = find_student_by_id(students, sid)
    if student is None:
        print("No student found with that ID.")
        return

    print("Leave field blank to keep it unchanged.")

    new_name = input(f"Name ({student['name']}): ").strip()
    if new_name != "":
        student["name"] = new_name

    new_age = input(f"Age ({student['age']}): ").strip()
    if new_age != "":
        try:
            student["age"] = int(new_age)
        except ValueError:
            print("Invalid age, keeping old value.")

    new_branch = input(f"Branch ({student['branch']}): ").strip()
    if new_branch != "":
        student["branch"] = new_branch

    new_cgpa = input(f"CGPA ({student['cgpa']}): ").strip()
    if new_cgpa != "":
        try:
            val = float(new_cgpa)
            if 0 <= val <= 10:
                student["cgpa"] = val
            else:
                print("CGPA out of range, keeping old value.")
        except ValueError:
            print("Invalid CGPA, keeping old value.")

    save_students(students)
    print("Student record updated.")


def delete_student(students):
    print("\n--- Delete Student ---")
    if not students:
        print("No records to delete.")
        return

    try:
        sid = int(input("Enter student ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return

    student = find_student_by_id(students, sid)
    if student is None:
        print("No student found with that ID.")
        return

    confirm = input(f"Are you sure you want to delete {student['name']}? (y/n): ").lower()
    if confirm == "y":
        students.remove(student)
        save_students(students)
        print("Student deleted.")
    else:
        print("Cancelled.")


def search_student(students):
    print("\n--- Search Student ---")
    if not students:
        print("No records available.")
        return

    keyword = input("Enter name or ID to search: ").strip().lower()

    results = []
    for s in students:
        if keyword == str(s["id"]) or keyword in s["name"].lower():
            results.append(s)

    if not results:
        print("No matching student found.")
        return

    print(f"{'ID':<5}{'Name':<20}{'Age':<6}{'Branch':<10}{'CGPA':<6}")
    print("-" * 47)
    for s in results:
        print(f"{s['id']:<5}{s['name']:<20}{s['age']:<6}{s['branch']:<10}{s['cgpa']:<6}")


def show_menu():
    print("\n========= STUDENT MANAGEMENT SYSTEM =========")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Exit")
    print("===============================================")


def main():
    students = load_students()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            search_student(students)
        elif choice == "6":
            print("Thanks for using Student Management System. Bye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
