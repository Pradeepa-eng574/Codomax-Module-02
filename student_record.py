import json
import os

FILE_NAME = "students.json"


def load_students():
    try:
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        return []
    except (json.JSONDecodeError, OSError):
        print("Error loading student records.")
        return []


def save_students(students):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
    except OSError:
        print("Error saving student records.")


def add_student(students):
    try:
        student_id = input("Enter Student ID: ")
        
        if any(s["id"] == student_id for s in students):
            print("Student ID already exists!")
            return

        name = input("Enter Student Name: ")
        age = int(input("Enter Student Age: "))
        course = input("Enter Course: ")

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "course": course
        }

        students.append(student)
        save_students(students)
        print("Student added successfully!")

    except ValueError:
        print("Please enter a valid age.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")

    for student in students:
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("----------------------")


def search_student(students):
    student_id = input("Enter Student ID to search: ")

    result = list(filter(
        lambda s: s["id"] == student_id,
        students
    ))

    if result:
        print("Student Found:", result[0])
    else:
        print("Student not found.")


def delete_student(students):
    student_id = input("Enter Student ID to delete: ")

    updated_students = [
        s for s in students if s["id"] != student_id
    ]

    if len(updated_students) < len(students):
        students[:] = updated_students
        save_students(students)
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
