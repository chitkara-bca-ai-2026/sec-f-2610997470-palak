books = [
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff", "Al Sweigart", "2020", "Programming"),
    ("Artificial Intelligence: A Modern Approach", "Stuart Russell", "2021", "AI"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering")
]

library_categories = {book[3] for book in books}
student_wishlist = {"AI", "Cloud Computing", "Robotics", "Cybersecurity"}

while True:
    print("==============================================")
    print("    LIBRARY BOOK & CATEGORY MANAGER")
    print("==============================================")
    print("\nSelect an operation:")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ").strip()

    if choice == "1":
        print("\n--- Current Library Catalog (Fixed Records) ---")
        for i, book in enumerate(books, 1):
            title, author, year, category = book
            print(f'{i}. "{title}" by {author} ({year}) | Genre: {category}')
        print(f"Total Books: {len(books)}")

    elif choice == "2":
        print("\n--- Add New Book Record ---")
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        year = input("Enter publication year: ").strip()
        category = input("Enter category/genre: ")
        if title and author and year and category:
            books.append((title, author, year, category))
            library_categories.add(category)
            print(f'\n[SUCCESS] "{title}" added as an immutable catalog record.')
            print(f'[INFO] Category set updated with: "{category}"')
        else:
            print("[ERROR] All fields are required.")

    elif choice == "3":
        print("\n--- Unique Categories Available in Library (Set) ---")
        for category in sorted(library_categories):
            print(f"- {category}")
        print(f"Total Unique Genres: {len(library_categories)}")

    elif choice == "4":
        print("\n--- Add to Student Wishlist ---")
        category = input("Enter requested category: ")
        student_wishlist.add(category)
        print(f'[SUCCESS] "{category}" added to student wishlist.')

    elif choice == "5":
        print("\n=============== CATEGORY GAP ANALYSIS ================")
        print(f"Library Holdings (Set): {sorted(library_categories)}")
        print(f"Student Wishlist (Set): {sorted(student_wishlist)}")
        print("------------------------------------------------")
        print(f"1. Already in Stock (Intersection &):\n   {sorted(library_categories & student_wishlist)}")
        print(f"\n2. Purchase Order Needed (Difference -):\n   {sorted(student_wishlist - library_categories)}")
        print(f"\n3. Full Combined Genre Coverage (Union |):\n   {sorted(library_categories | student_wishlist)}")
        print("===============================================")

    elif choice == "6":
        print("\nThank you for using the Library Manager. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")