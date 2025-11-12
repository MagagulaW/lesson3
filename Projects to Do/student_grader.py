students = {}

def add_student():
    name = input("Enter student name: ")
    try:
        mark = float(input("Enter student mark: "))
        students[name] = mark
        print("✅ Student added!")
    except ValueError:
        print("⚠️ Invalid mark. Enter a number.")

def view_students():
    if not students:
        print("No students added yet.")
    else:
        for name, mark in students.items():
            print(f"{name}: {mark}")

def calculate_average():
    if students:
        avg = sum(students.values()) / len(students)
        print(f"📊 Class average: {avg:.2f}")
    else:
        print("No data to calculate average.")

while True:
    print("\n1. Add Student\n2. View Students\n3. View Class Average\n4. Exit")
    choice = input("Choose option: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        calculate_average()
    elif choice == "4":
        break
    else:
        print("Invalid choice.")
