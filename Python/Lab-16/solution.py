history = []

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return None
    return a / b

def modulus(a, b):
    if b == 0:
        return None
    return a % b

def power(base, exp=2):
    return base ** exp

def format_number(x):
    if x == int(x):
        return int(x)
    return x

while True:
    print("\n=== ENTERPRISE MODULAR UTILITY CALCULATOR ===")
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (x)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculator History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    if choice == "8":
        print("Exiting calculator. Goodbye!")
        break

    if choice == "7":
        print("\n--- Calculator History ---")
        if len(history) == 0:
            print("No calculations performed yet.")
        else:
            for item in history:
                print(item)
        continue

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid choice! Please enter a number between 1 and 8.")
        continue

    if choice == "6":
        base = float(input("Enter base number: "))
        exp_input = input("Enter exponent (press Enter for default Square): ")
        if exp_input == "":
            result = power(base)
            exp = 2
        else:
            exp = float(exp_input)
            result = power(base, exp)

        result = format_number(result)
        base = format_number(base)
        exp = format_number(exp)
        record = f"{base} ^ {exp} = {result}"
        print(f"[RESULT] {record}")
        history.append(record)
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        result = add(a, b)
        record = f"{format_number(a)} + {format_number(b)} = {format_number(result)}"

    elif choice == "2":
        result = subtract(a, b)
        record = f"{format_number(a)} - {format_number(b)} = {format_number(result)}"

    elif choice == "3":
        result = multiply(a, b)
        record = f"{format_number(a)} x {format_number(b)} = {format_number(result)}"

    elif choice == "4":
        result = divide(a, b)
        if result is None:
            print("Error: Cannot divide by zero!")
            continue
        record = f"{format_number(a)} / {format_number(b)} = {format_number(result)}"

    elif choice == "5":
        result = modulus(a, b)
        if result is None:
            print("Error: Cannot find modulus by zero!")
            continue
        record = f"{format_number(a)} % {format_number(b)} = {format_number(result)}"

    print(f"[RESULT] {record}")
    history.append(record)