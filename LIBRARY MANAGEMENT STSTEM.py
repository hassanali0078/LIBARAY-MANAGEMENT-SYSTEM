
books = {}

def add_book():
    book_id = input("Enter Book ID: ")

    if book_id in books:
        print("Book already exists!")
    else:
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        books[book_id] = {
            "title": title,
            "author": author,
            "available": True
        }

        print("Book added successfully!")


def remove_book():
    book_id = input("Enter Book ID: ")

    if book_id in books:
        del books[book_id]
        print("Book removed successfully!")
    else:
        print("Book not found!")


def search_book():
    title = input("Enter Book Title: ").lower()
    found = False

    for book_id in books:
        if title in books[book_id]["title"].lower():
            print("Book ID:", book_id)
            print("Title:", books[book_id]["title"])
            print("Author:", books[book_id]["author"])
            found = True

    if not found:
        print("Book not found!")


def issue_book():
    book_id = input("Enter Book ID: ")

    if book_id in books:
        if books[book_id]["available"]:
            books[book_id]["available"] = False
            print("Book issued successfully!")
        else:
            print("Book is already issued!")
    else:
        print("Book not found!")


def return_book():
    book_id = input("Enter Book ID: ")

    if book_id in books:
        if not books[book_id]["available"]:
            books[book_id]["available"] = True
            print("Book returned successfully!")
        else:
            print("Book was not issued!")
    else:
        print("Book not found!")


def display_books():
    if len(books) == 0:
        print("Library is empty!")
    else:
        for book_id in books:
            print("------------------")
            print("Book ID:", book_id)
            print("Title:", books[book_id]["title"])
            print("Author:", books[book_id]["author"])

            if books[book_id]["available"]:
                print("Status: Available")
            else:
                print("Status: Issued")


while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Remove Book")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Display Books")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        remove_book()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        display_books()
    elif choice == "7":
        print("Thank you for using the Library!")
        break
    else:
        print("Invalid choice!")
