import pysonar_scanner
print("Sonar setup successfully connected!")
try:
    print("Starting SonarQube Code Analysis... Please wait.")

    pysonar_scanner.scan()

    print("Analysis finished successfully!")
except Exception as e:
    print("Analysis mein koi masla aaya:", e)

students = {}

def add_student():
    student_id = input("Enter Student ID: ")

    if student_id in students:
        print("Student ID already exists!")
    else:
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")
        department = input("Enter Department: ")

        students[student_id] = {
            "Name": name,
            "Age": age,
            "Department": department
        }

        print("Student added successfully!\n")


def display_students():
    if not students:
        print("No student records found.\n")
    else:
        print("\n----- Student Records -----")

        for sid, info in students.items():
            print(f"\nStudent ID: {sid}")
            print(f"Name: {info['Name']}")
            print(f"Age: {info['Age']}")
            print(f"Department: {info['Department']}")


def search_student():
    student_id = input("Enter Student ID to search: ")

    if student_id in students:
        print("\nStudent Found!")
        print(f"Name: {students[student_id]['Name']}")
        print(f"Age: {students[student_id]['Age']}")
        print(f"Department: {students[student_id]['Department']}")
    else:
        print("Student not found.\n")


def update_student():
    student_id = input("Enter Student ID to update: ")

    if student_id in students:
        name = input("Enter New Name: ")
        age = input("Enter New Age: ")
        department = input("Enter New Department: ")

        students[student_id] = {
            "Name": name,
            "Age": age,
            "Department": department
        }

        print("Student record updated successfully!\n")
    else:
        print("Student not found.\n")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    if student_id in students:
        del students[student_id]
        print("Student deleted successfully!\n")
    else:
        print("Student not found.\n")


while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()

    elif choice == '2':
        display_students()

    elif choice == '3':
        search_student()

    elif choice == '4':
        update_student()

    elif choice == '5':
        delete_student()

    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")

