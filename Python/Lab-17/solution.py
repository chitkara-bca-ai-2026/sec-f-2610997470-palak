students = {
    "101": {"name": "Aman", "marks": [85, 90, 78]},
    "102": {"name": "Riya", "marks": [92, 88, 95]},
    "103": {"name": "Karan", "marks": [75, 80, 82]}
}

def calculate_result(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average

def display_student(roll, student):
    marks = student["marks"]
    total, average = calculate_result(marks)
    print(f"Roll No: {roll} | Name: {student['name']} | Marks: {marks} | Total: {total} | Average: {average:.2f}%")

def add_student(records, roll, name, marks):
    if roll in records:
        print(f"[ERROR] Student with Roll Number '{roll}' already exists!")
    else:
        records[roll] = {"name": name, "marks": marks}
        print(f"[SUCCESS] Student \"{name}\" (Roll No: {roll}) added successfully.")

while True:
    print("\n----------------------------------------")
    print("    STUDENT RECORDS MANAGEMENT SYSTEM")
    print("----------------------------------------")
    print("\nSelect an operation:")
    print("1. Display All Students")
    print("2. Add New Student")
    print("3. Search Student")
    print("4. Exit")

    choice = input("\nEnter choice (1-4): ").strip()

    if choice == "1":
        print("\n--- All Student Records ---")
        if len(students) == 0:
            print("No records found.")
        else:
            for roll, data in students.items():
                display_student(roll, data)
            print(f"Total Students: {len(students)}")

    elif choice == "2":
        roll = input("Enter Roll Number: ").strip()
        name = input("Enter Student Name: ").strip()
        print("Enter marks for 3 subjects:")
        m1 = int(input("Subject 1: "))
        m2 = int(input("Subject 2: "))
        m3 = int(input("Subject 3: "))
        marks_list = [m1, m2, m3]
        add_student(students, roll, name, marks_list)

    elif choice == "3":
        roll = input("Enter Roll Number to search: ").strip()
        if roll in students:
            print("[SUCCESS] Found")
            display_student(roll, students[roll])
        else:
            print(f"[ERROR] No student found with Roll Number '{roll}'.")

    elif choice == "4":
        print("Thank you for using The Student Records System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-4.")