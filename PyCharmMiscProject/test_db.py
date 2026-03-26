"""
📚 Student Management System
Author: Yaswanth Kumar
Description: A menu-driven application to manage student records using Python and SQLite.
Features:
    - View all students
    - Search student by name
    - Add new student
    - Update student marks
    - Delete student
    - Assign grades automatically
"""

import sqlite3

# =======================
# Database Connection
# =======================
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    roll_no INTEGER PRIMARY KEY,
    department TEXT,
    age INTEGER,
    mobile TEXT,
    marks INTEGER,
    grade TEXT
)
""")
conn.commit()

# =======================
# Functions
# =======================
def clear_and_insert_data():
    """Initial insert of sample data"""
    students = [
        {"name":"yaswanth","roll_no":101,"department":"cse","age":19,"mobile":"7416351529","marks":90},
        {"name":"abhi","roll_no":102,"department":"eee","age":19,"mobile":"4416351529","marks":60},
        {"name":"guna","roll_no":103,"department":"ece","age":19,"mobile":"5416351529","marks":80},
        {"name":"rama","roll_no":104,"department":"cse","age":19,"mobile":"6416351529","marks":70},
        {"name":"lashmana","roll_no":105,"department":"ece","age":19,"mobile":"3416351529","marks":89}
    ]

    # Clear old data
    cursor.execute("DELETE FROM students")
    conn.commit()

    # Insert fresh data
    for s in students:
        cursor.execute("""
        INSERT INTO students (name, roll_no, department, age, mobile, marks)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (s["name"], s["roll_no"], s["department"], s["age"], s["mobile"], s["marks"]))

    conn.commit()
    print("\n✅ Sample data inserted successfully!\n")

def view_students():
    """View all students"""
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    print("\n📋 All Students:")
    for row in rows:
        print(row)

def search_student():
    """Search student by name"""
    name = input("Enter student name to search: ")
    cursor.execute("SELECT * FROM students WHERE name = ?", (name,))
    result = cursor.fetchall()
    if result:
        print("\n✅ Student Found:")
        for row in result:
            print(row)
    else:
        print("\n❌ Student not found")

def add_student():
    """Add a new student"""
    name = input("Enter name: ")
    roll = int(input("Enter roll number: "))
    dept = input("Enter department: ")
    age = int(input("Enter age: "))
    mobile = input("Enter mobile number: ")
    marks = int(input("Enter marks: "))

    cursor.execute("""
    INSERT INTO students (name, roll_no, department, age, mobile, marks)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, roll, dept, age, mobile, marks))
    conn.commit()
    print("\n✅ Student added successfully!")

def update_marks():
    """Update marks for a student"""
    roll = int(input("Enter roll number to update marks: "))
    marks = int(input("Enter new marks: "))
    cursor.execute("UPDATE students SET marks = ? WHERE roll_no = ?", (marks, roll))
    conn.commit()
    print("\n✅ Marks updated successfully!")

def delete_student():
    """Delete a student record"""
    roll = int(input("Enter roll number to delete student: "))
    cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll,))
    conn.commit()
    print("\n✅ Student deleted successfully!")

def assign_grades():
    """Assign grades automatically based on marks"""
    cursor.execute("SELECT roll_no, marks FROM students")
    students_data = cursor.fetchall()
    for roll, marks in students_data:
        if marks < 40:
            grade = "Fail"
        elif marks <= 60:
            grade = "C"
        elif marks <= 80:
            grade = "B"
        else:
            grade = "A"
        cursor.execute("UPDATE students SET grade = ? WHERE roll_no = ?", (grade, roll))
    conn.commit()
    print("\n✅ Grades assigned successfully!")

# =======================
# Main Menu
# =======================
def main_menu():
    clear_and_insert_data()
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. View All Students")
        print("2. Search Student")
        print("3. Add New Student")
        print("4. Update Student Marks")
        print("5. Delete Student")
        print("6. Assign Grades")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            view_students()
        elif choice == "2":
            search_student()
        elif choice == "3":
            add_student()
        elif choice == "4":
            update_marks()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            assign_grades()
        elif choice == "7":
            print("\nExiting program... Goodbye!")
            break
        else:
            print("\n❌ Invalid choice! Try again.")

if __name__ == "__main__":
    main_menu()