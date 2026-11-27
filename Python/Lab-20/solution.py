import os

filename = "./sec-f-2610997470-palak/Python/Lab-20/daily_log.txt"

def append_entry(filename, entry):
    with open(filename, "a") as file:
        file.write(entry + "\n")
    print(f"[SUCCESS] New entry logged to '{filename}'.")

def display_log(filename):
    if not os.path.exists(filename):
        return "No log file exists yet. Please add an entry first."
    with open(filename, "r") as file:
        lines = file.read().splitlines()

    print("\n=============== DAILY LOG BOOK ===============")
    for i, line in enumerate(lines, 1):
        print(f"[{i:02d}] {line}")
    print(f"\nTotal Logged Entries: {len(lines)}")
    print("=============================================")
    return ""

while True:
    print("\n========================================")
    print("         OFFICE DAILY LOG BOOK")
    print("========================================")
    print("\nSelect an operation:")
    print("1. Add Log Entry")
    print("2. Display Complete Log")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        entry = input("Enter log entry: ")
        append_entry(filename, entry)

    elif choice == "2":
        print(display_log(filename))

    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-3.")