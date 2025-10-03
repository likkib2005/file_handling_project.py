import os

FILENAME = "students.txt"

def add_student():
    with open(FILENAME, "a") as f:
        name = input("Enter name: ")
        roll = input("Enter roll number: ")
        marks = input("Enter marks: ")
        f.write(f"{roll},{name},{marks}\n")
    print("Student added successfully!\n")

def view_students():
    with open(FILENAME, "r") as f:
        data = f.readlines()
        if not data:
            print("No records found!\n")
        else:
            for line in data:
                roll, name, marks = line.strip().split(",")
                print(f"Roll: {roll}, Name: {name}, Marks: {marks}")

def search_student():
    roll_no = input("Enter roll number to search: ")
    with open(FILENAME, "r") as f:
        found = False
        for line in f:
            roll, name, marks = line.strip().split(",")
            if roll == roll_no:
                print(f"Found → Roll: {roll}, Name: {name}, Marks: {marks}")
                found = True
                break
        if not found:
            print("Student not found!")

def update_student():
    roll_no = input("Enter roll number to update: ")
    lines = []
    updated = False
    with open(FILENAME, "r") as f:
        lines = f.readlines()
    with open(FILENAME, "w") as f:
        for line in lines:
            roll, name, marks = line.strip().split(",")
            if roll == roll_no:
                new_marks = input("Enter new marks: ")
                f.write(f"{roll},{name},{new_marks}\n")
                updated = True
            else:
                f.write(line)
    if updated:
        print("Marks updated successfully!\n")
    else:
        print("Student not found!")

def delete_student():
    roll_no = input("Enter roll number to delete: ")
    lines = []
    deleted = False
    with open(FILENAME, "r") as f:
        lines = f.readlines()
    with open(FILENAME, "w") as f:
        for line in lines:
            roll, name, marks = line.strip().split(",")
            if roll != roll_no:
                f.write(line)
            else:
                deleted = True
    if deleted:
        print("Student deleted successfully!\n")
    else:
        print("Student not found!")

# Main menu
while True:
    print("\n--- Student Report Card System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.")
