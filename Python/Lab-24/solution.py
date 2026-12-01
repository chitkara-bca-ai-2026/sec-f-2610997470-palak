import csv

def read_all_students(filename):
    f = open(filename, "r")
    reader = csv.reader(f)

    print("---------- ALL ENROLLED STUDENTS ----------")
    print("Roll No  Name  Subject  Marks")
    print("------------------------------------------")

    count = 0
    for row in reader:
        if row[0] == "Roll_No":
            continue
        print(f"{row[0]}  {row[1]}  {row[2]}  {row[3]}")
        count = count + 1

    f.close()
    print("------------------------------------------")
    print(f"Total Records : {count}")

def filter_students_above_threshold(filename, threshold=50):
    f = open(filename, "r")
    reader = csv.reader(f)

    print("---------- STUDENTS WITH MARKS > 50 ----------")
    print("Roll No  Name  Subject  Marks")
    print("------------------------------------------")

    count = 0
    for row in reader:
        if row[0] == "Roll_No":
            continue
        marks = int(row[3])
        if marks > threshold:
            print(f"{row[0]}  {row[1]}  {row[2]}  {row[3]}")
            count = count + 1

    f.close()
    print("------------------------------------------")
    print(f"Qualified Students Count : {count}")

f = open("students_data.csv", "w")
f.write("Roll_No,Name,Subject,Marks\n")
f.write("101,Aman,Python,85\n")
f.write("102,Riya,Python,92\n")
f.write("103,Karan,Python,45\n")
f.write("104,Neha,Python,78\n")
f.write("105,Rohit,Python,38\n")
f.write("106,Sanju,Python,62\n")
f.close()

while True:
    print("========================================")
    print("    STUDENT RESULT ANALYSIS SYSTEM")
    print("========================================")
    print()
    print("Select an operation:")
    print("1. Display All Students from CSV")
    print("2. Filter Students (Marks > 50)")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        read_all_students("students_data.csv")
        print()

    elif choice == "2":
        filter_students_above_threshold("students_data.csv", 50)
        print()

    elif choice == "3":
        print("Thank you for using Student Result Analysis System. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
        print()
        