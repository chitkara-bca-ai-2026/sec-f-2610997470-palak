def append_entry(filename, entry):
    try:
        with open(filename, "a") as file:
            file.write(entry + "\n")
        print(f"[SUCCESS] New entry logged to '{filename}'.")
    except FileNotFoundError:
        print("[ERROR] Folder not found. Check the file path.")
    except PermissionError:
        print("[ERROR] Permission denied. Cannot write to file.")
    except OSError as e:
        print(f"[ERROR] Could not save entry: {e}")

def display_log(filename):
    try:
        with open(filename, "r") as file:
            lines = file.read().splitlines()

        print("\n=============== DAILY LOG BOOK ===============")
        for i, line in enumerate(lines, 1):
            print(f"[{i:02d}] {line}")
        print(f"\nTotal Logged Entries: {len(lines)}")
        print("=============================================")
        return ""
    except FileNotFoundError:
        return "No log file exists yet. Please add an entry first."
    except OSError as e:
        return f"[ERROR] Could not read log: {e}"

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
        append_entry("daily_log.txt", entry)

    elif choice == "2":
        print(display_log("daily_log.txt"))

    elif choice == "3":
        print("Thank you for using the Daily Log Book. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter 1-3.")
