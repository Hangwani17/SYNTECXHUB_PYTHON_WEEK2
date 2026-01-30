import json
import os

DATA_FILE = "students.json"


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                self.students = json.load(file)

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        student_id = input("Enter student ID: ")

        for s in self.students:
            if s["id"] == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter student name: ")
        grade = input("Enter student grade: ")

        student = Student(student_id, name, grade)
        self.students.append(student.to_dict())
        self.save_data()
        print("Student added successfully!")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return

        for s in self.students:
            print(f"ID: {s['id']} | Name: {s['name']} | Grade: {s['grade']}")

    def delete_student(self):
        student_id = input("Enter student ID to delete: ")
        self.students = [s for s in self.students if s["id"] != student_id]
        self.save_data()
        print("Student deleted (if ID existed).")


def main():
    manager = StudentManager()

    while True:
        print("\n1. Add Student\n2. List Students\n3. Delete Student\n4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.list_students()
        elif choice == "3":
            manager.delete_student()
        elif choice == "4":
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()
