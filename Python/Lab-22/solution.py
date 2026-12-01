def search_keyword(filename, keyword):
    f = open(filename, "r")
    total = 0

    print(f"--- Search Results for '{keyword}' ---")
    line_no = 1
    for line in f:
        if keyword.lower() in line.lower():
            count = line.lower().count(keyword.lower())
            total = total + count
            print(f"Line {line_no} ({count} match): {line.strip()}")
        line_no = line_no + 1

    f.close()

    if total > 0:
        print()
        print(f"[FOUND] Total occurrences of '{keyword}': {total}")
    else:
        print(f"[NOT FOUND] '{keyword}' not found in the document.")

def display_document(filename):
    f = open(filename, "r")
    print("--- Full Report Document (report.txt) ---")
    line_no = 1
    for line in f:
        print(f"{line_no} | {line.strip()}")
        line_no = line_no + 1
    f.close()

f = open("report.txt", "w")
f.write("Annual Technology and AI Progress Report.\n")
f.write("The adoption of Artificial intelligence accelerated across business units.\n")
f.write("AI algorithms improved diagnostic accuracy in healthcare operations.\n")
f.write("Data engineering pipelines were upgraded to support real-time data streaming.\n")
f.write("The company plans further investments in AI research and machine learning.\n")
f.close()

while True:
    print("========================================")
    print("    KEYWORD SEARCH UTILITY")
    print("========================================")
    print()
    print("Select an operation:")
    print("1. Search Keyword in Document")
    print("2. View Full Document")
    print("3. Exit")
    print()
    choice = input("Enter choice (1-3): ")

    if choice == "1":
        keyword = input("Enter keyword to search: ")
        search_keyword("report.txt", keyword)
        print()

    elif choice == "2":
        display_document("report.txt")
        print()

    elif choice == "3":
        print("Thank you for using Keyword Search Utility. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
        print()
        