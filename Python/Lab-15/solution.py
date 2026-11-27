students = {
    "101": {"Name": "Aman", "Branch": "BCA AI", "Semester": "1", "Marks": [85, 90, 78]},
    "102": {"Name": "Riya", "Branch": "BCA AI", "Semester": "1", "Marks": [92, 88, 95]},
    "103": {"Name": "Karan", "Branch": "BCA AI", "Semester": "1", "Marks": [74, 80, 82]}
}

while True:
    print("\n========================================")
    print("    STUDENT INFORMATION MANAGEMENT SYSTEM")
    print("========================================")
    print("\nSelect an operation:")
    print("1. View All Students")
    print("2. Search Student by Roll Number")
    print("3. Register New Student")
    print("4. Update Student Details")
    print("5. View Academic Performance")
    print("6. Delete Student Record")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ").strip()

    if choice == "1":
        print("\n--- Enrolled Student Records ---")
        for roll, student in students.items():
            print(f"Roll No: {roll}  |  Name: {student['Name']}  |  Branch: {student['Branch']}  |  Sem: {student['Semester']}  |  Marks: {student['Marks']}")
        print(f"Total Enrolled Students: {len(students)}")

    elif choice == "2":
        roll = input("Enter Roll Number to search: ").strip()
        student = students.get(roll)
        if student:
            print(f"\n[FOUND] Record for Roll No {roll}:")
            print(f"  Name     : {student['Name']}")
            print(f"  Branch   : {student['Branch']}")
            print(f"  Semester : {student['Semester']}")
            print(f"  Marks    : {student['Marks']}")
        else:
            print(f"[ERROR] No student found with Roll No: {roll}")

    elif choice == "3":
        print("\n--- Register New Student ---")
        roll = input("Enter Roll Number: ").strip()
        if roll in students:
            print(f"[ERROR] Roll No {roll} already exists.")
        else:
            name = input("Enter Student Name: ")
            branch = input("Enter Branch (e.g. BCA AI): ")
            semester = input("Enter Semester: ").strip()
            print("Enter marks obtained in 3 subjects:")
            marks = []
            for i in range(1, 4):
                marks.append(int(input(f"  Subject {i}: ")))
            students[roll] = {"Name": name, "Branch": branch, "Semester": semester, "Marks": marks}
            print(f"\n[SUCCESS] Student '{name}' (Roll No: {roll}) registered successfully.")

    elif choice == "4":
        roll = input("Enter Roll Number to update: ").strip()
        if roll in students:
            student = students[roll]
            print(f"Current details for {student['Name']} (Roll {roll}):")
            print(f"1. Branch: {student['Branch']}  |  2. Semester: {student['Semester']}")
            field = input("Choose field to update (1 for Branch, 2 for Semester): ").strip()
            if field == "1":
                student["Branch"] = input("Enter new branch: ")
                print(f"[SUCCESS] Branch updated to '{student['Branch']}'.")
            elif field == "2":
                student["Semester"] = input("Enter new semester: ").strip()
                print(f"[SUCCESS] Semester updated to '{student['Semester']}'.")
            else:
                print("Invalid field.")
        else:
            print(f"[ERROR] No student found with Roll No: {roll}")

    elif choice == "5":
        roll = input("Enter Roll Number for Academic Performance: ").strip()
        student = students.get(roll)
        if student:
            total = sum(student["Marks"])
            average = total / len(student["Marks"])
            result = "PASS" if average >= 40 else "FAIL"
            print("\n================ ACADEMIC REPORT ================")
            print(f"Student Name : {student['Name']} (Roll: {roll})")
            print(f"Subject Marks: {student['Marks']}")
            print(f"Total Marks  : {total} / 300")
            print(f"Average Marks: {average:.2f}%")
            print(f"Final Result : {result}")
            print("=============================================")
        else:
            print(f"[ERROR] No student found with Roll No: {roll}")

    elif choice == "6":
        roll = input("Enter Roll Number to delete: ").strip()
        removed = students.pop(roll, None)
        if removed:
            print(f"\n[SUCCESS] Record for '{removed['Name']}' (Roll No: {roll}) deleted successfully.")
        else:
            print(f"[ERROR] No student found with Roll No: {roll}")

    elif choice == "7":
        print("\nThank you for using Student Information System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 7.")