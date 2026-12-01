def store_student(filename, name, marks):
    f = open(filename, "a")
    f.write(f"{name},{marks}\n")
    f.close()
    print(f"SUCCESS: Record for '{name}' ({marks} marks) stored successfully.")

def display_and_calculate(filename):
    f = open(filename, "r")

    print("---------- STUDENT MARKS LEDGER ----------")
    print("No.  Student Name  Marks Obtained")

    total = 0
    count = 0
    no = 1

    for line in f:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        name = parts[0]
        marks = int(parts[1])
        print(f"{no}  {name}  {marks}")
        total = total + marks
        count = count + 1
        no = no + 1

    f.close()

    print("------------------------------------")
    if count > 0:
        average = total / count
        print(f"Total Students : {count}")
        print(f"Total Marks : {total}")
        print(f"Class Average : {average:.2f}")
    else:
        print("No records found.")

f = open("student_marks.txt", "w")
f.write("Aman,85\n")
f.write("Riya,92\n")
f.write("Karan,78\n")
f.close()

while True:
    print("========================================")
    print("    STUDENT MARKS FILE HANDLING TOOL")
    print("========================================")
    print()
    print("Select an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        display_and_calculate("student_marks.txt")
        print()

    elif choice == "2":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Marks (0-100): "))
        if marks < 0 or marks > 100:
            print("Invalid marks. Please enter marks between 0 and 100.")
        else:
            store_student("student_marks.txt", name, marks)
        print()

    elif choice == "3":
        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
        print()
        