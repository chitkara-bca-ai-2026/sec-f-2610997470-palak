import os

filename = "./sec-f-2610997470-palak/Python/Lab-19/notes.txt"

def write_notes(filename, content):
    with open(filename, "w") as file:
        file.write(content)
    print(f"[SUCCESS] Notes successfully saved to '{filename}'.")

def read_notes(filename):
    if not os.path.exists(filename):
        return "No notes file exists yet. Please save notes first."
    with open(filename, "r") as file:
        return file.read()

while True:
    print("\n========================================")
    print("    STUDENT NOTES MANAGEMENT SYSTEM")
    print("========================================")
    print("\nSelect an operation:")
    print("1. Write / Save Notes")
    print("2. View Saved Notes")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":
        content = input("Enter notes to save: ")
        write_notes(filename, content)

    elif choice == "2":
        print("\n--- Notes Content (notes.txt) ---")
        print(read_notes(filename))

    elif choice == "3":
        print("Thank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-3.")