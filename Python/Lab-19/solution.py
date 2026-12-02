def write_notes(filename, content):
    try:
        with open(filename, "w") as file:
            file.write(content)
        print(f"[SUCCESS] Notes successfully saved to '{filename}'.")
    except FileNotFoundError:
        print("[ERROR] Folder not found. Check the file path.")
    except PermissionError:
        print("[ERROR] Permission denied. Cannot write to file.")
    except OSError as e:
        print(f"[ERROR] Could not save notes: {e}")

def read_notes(filename):
    try:
        with open(filename, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "No notes file exists yet. Please save notes first."
    except OSError as e:
        return f"[ERROR] Could not read notes: {e}"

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
        write_notes("notes.txt", content)

    elif choice == "2":
        print("\n--- Notes Content (notes.txt) ---")
        print(read_notes("notes.txt"))

    elif choice == "3":
        print("Thank you for using the Notes Management System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-3.")
