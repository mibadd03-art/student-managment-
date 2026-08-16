import json

students = []


# Load students from file
def load_students():
    global students

    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except:
        students = []


# Save students to file
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Add Student
def add_student():

    print("\n--- Add Student ---")

    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))

    marks = []

    for i in range(3):
        mark = float(input("Enter mark: "))
        marks.append(mark)

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "marks": marks
    }

    students.append(student)

    save_students()

    print("Student added successfully!")


# View Students
def view_students():

    print("\n--- All Students ---")

    if len(students) == 0:
        print("No students found.")
    else:
        for student in students:

            print("\nID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])


# Search Student
def search_student():

    print("\n--- Search Student ---")

    student_id = int(input("Enter student ID: "))

    found = False

    for student in students:

        if student["id"] == student_id:

            print("\nStudent Found")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Marks:", student["marks"])

            found = True

    if found == False:
        print("Student not found.")


# Update Student
def update_student():

    print("\n--- Update Student ---")

    student_id = int(input("Enter student ID: "))

    found = False

    for student in students:

        if student["id"] == student_id:

            print("1. Update Name")
            print("2. Update Age")
            print("3. Update Marks")

            choice = input("Enter choice: ")

            if choice == "1":

                student["name"] = input("Enter new name: ")

            elif choice == "2":

                student["age"] = int(input("Enter new age: "))

            elif choice == "3":

                new_marks = []

                for i in range(3):
                    mark = float(input("Enter new mark: "))
                    new_marks.append(mark)

                student["marks"] = new_marks

            else:
                print("Invalid choice.")
                return

            save_students()

            print("Student updated successfully!")

            found = True

    if found == False:
        print("Student not found.")


# Delete Student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = int(input("Enter student ID: "))

    found = False

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            save_students()

            print("Student deleted successfully!")

            found = True
            break

    if found == False:
        print("Student not found.")


# Show Average
def show_average():

    print("\n--- Student Average ---")

    student_id = int(input("Enter student ID: "))

    found = False

    for student in students:

        if student["id"] == student_id:

            total = sum(student["marks"])
            number = len(student["marks"])

            average = total / number

            print("Name:", student["name"])
            print("Average:", average)

            found = True

    if found == False:
        print("Student not found.")


# Main Program
load_students()

while True:

    print("\n==============================")
    print(" STUDENT MANAGEMENT SYSTEM")
    print("==============================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Show Student Average")
    print("7. Exit")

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
        show_average()

    elif choice == "7":
        print("Program ended.")
        break

    else:
        print("Invalid choice.")