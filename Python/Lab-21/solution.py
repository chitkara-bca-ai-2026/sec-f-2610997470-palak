def get_document_statistics(filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    line_count = len(lines)
    word_count = 0
    char_count = 0

    for line in lines:
        words = line.split()
        word_count = word_count + len(words)
        char_count = char_count + len(line)

    return (line_count, word_count, char_count)

def display_document(filename):
    f = open(filename, "r")
    lines = f.readlines()
    f.close()

    print("--- Document Preview (document.txt) ---")
    for i in range(len(lines)):
        print(f"{i + 1} | {lines[i]}", end="")

f = open("document.txt", "w")
f.write("Artificial Intelligence is transforming modern industries.\n")
f.write("Python provides powerful libraries for text processing and data analysis.\n")
f.write("Developers use file handling to store and retrieve persistent records.\n")
f.write("Modular programming ensures code is clean, reusable, and easy to maintain.\n")
f.close()

while True:
    print("========================================")
    print("    DOCUMENT STATISTICS ANALYZER")
    print("========================================")
    print()
    print("Select an operation:")
    print("1. Calculate Document Statistics")
    print("2. Display Document Content")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        lines, words, chars = get_document_statistics("document.txt")
        print("---------- DOCUMENT REPORT ----------")
        print("Target File     : document.txt")
        print(f"Total Lines     : {lines}")
        print(f"Total Words     : {words}")
        print(f"Total Characters : {chars}")
        print("------------------------------------")
        print()

    elif choice == "2":
        display_document("document.txt")
        print()
        print()

    elif choice == "3":
        print("Thank you for using Document Statistics Analyzer. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
        print()
        