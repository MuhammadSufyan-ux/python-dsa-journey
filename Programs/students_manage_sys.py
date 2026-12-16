# Student Record Manager
# Ab File Handling aur Exception Handling dono ko combine karte hain.

# Project features:
# 1. Add student record.
# 2. View student records.
# 3. Handle invalid input.
# 4. Handle missing file.
# 5. Append records without deleting old data.





def add_student():
    try:
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        course = input("Enter course: ")

        with open("students.txt", "a") as file:
            file.write(f"{name},{age},{course}\n")

        print("Student saved successfully!")

    except ValueError:
        print("Age must be an integer!")

    except OSError:
        print("File operation failed!")


def view_students():
    try:
        with open("students.txt", "r") as file:
            data = file.read()

            if data:
                print("\nStudent Records:")
                print(data)
            else:
                print("No records found!")

    except FileNotFoundError:
        print("Student file does not exist!")


while True:

    print("\n===== STUDENT RECORD MANAGER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
