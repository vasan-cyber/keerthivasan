library = []

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Add Book
    if choice == "1":
        book = input("Enter book name: ")
        library.append(book)
        print(book, "added successfully!")

    # View Books
    elif choice == "2":
        if len(library) == 0:
            print("No books available.")
        else:
            print("\nBooks in Library:")
            for book in library:
                print("-", book)

    # Search Book
    elif choice == "3":
        search = input("Enter book name to search: ")

        if search in library:
            print(search, "is available.")
        else:
            print(search, "not found.")

    # Borrow Book
    elif choice == "4":
        borrow = input("Enter book name to borrow: ")

        if borrow in library:
            library.remove(borrow)
            print("You borrowed", borrow)
        else:
            print("Book not available.")

    # Return Book
    elif choice == "5":
        return_book = input("Enter book name to return: ")
        library.append(return_book)
        print(return_book, "returned successfully!")

    # Exit
    elif choice == "6":
        print("Not available")
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
