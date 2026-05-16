books = []
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")

    try:
        quantity = int(input("Enter quantity: "))

        if quantity < 0:
            print("Quantity cannot be negative")
            return

    except:
        print("Invalid quantity")
        return

    books.append({
        "title": title,
        "author": author,
        "quantity": quantity
    })

    print("Book added successfully")


def view_books():

    if len(books) == 0:
        print("No books available")
        return

    print("\nAvailable Books:\n")

    count = 1
    for book in books:
        print(count, ". Title:", book["title"])
        print("   Author:", book["author"])
        print("   Quantity:", book["quantity"])
        print()

        count += 1


def search_book():

    title = input("Enter book title to search: ")

    for book in books:

        if book["title"].lower() == title.lower():

            print("\nBook Found")
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Quantity:", book["quantity"])

            return

    print("Book not found")


def borrow_book():

    title = input("Enter book title to borrow: ")

    for book in books:

        if book["title"].lower() == title.lower():

            if book["quantity"] > 0:
                book["quantity"] = book["quantity"] - 1
                print("Book borrowed successfully")

            else:
                print("Book is unavailable")

            return

    print("Book not found")
def return_book():
    title = input("Enter book title to return: ")
    for book in books:

        if book["title"].lower() == title.lower():

            book["quantity"] = book["quantity"] + 1
            print("Book returned successfully")

            return

    print("Book not found")

while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        borrow_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        print("Exiting system...")
        break

    else:
        print("Invalid choice")