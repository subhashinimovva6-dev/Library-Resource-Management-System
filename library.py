library = {}

def add_book():
    book_id = input("Enter Book ID: ")

    if book_id in library:
        print("Book ID already exists!")
    else:
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        library[book_id] = {
            "Title": title,
            "Author": author,
            "Status": "Available"
        }

        print("Book Added Successfully!")

def view_books():
    if not library:
        print("No Books Available!")
    else:
        print("\n------ Library Books ------")
        for book_id, details in library.items():
            print(f"\nBook ID : {book_id}")
            print(f"Title   : {details['Title']}")
            print(f"Author  : {details['Author']}")
            print(f"Status  : {details['Status']}")

def search_book():
    book_id = input("Enter Book ID to Search: ")

    if book_id in library:
        details = library[book_id]
        print("\nBook Found")
        print("Title :", details["Title"])
        print("Author :", details["Author"])
        print("Status :", details["Status"])
    else:
        print("Book Not Found!")

def issue_book():
    book_id = input("Enter Book ID to Issue: ")

    if book_id in library:
        if library[book_id]["Status"] == "Available":
            library[book_id]["Status"] = "Issued"
            print("Book Issued Successfully!")
        else:
            print("Book is Already Issued!")
    else:
        print("Book Not Found!")

def return_book():
    book_id = input("Enter Book ID to Return: ")

    if book_id in library:
        if library[book_id]["Status"] == "Issued":
            library[book_id]["Status"] = "Available"
            print("Book Returned Successfully!")
        else:
            print("Book is Already Available!")
    else:
        print("Book Not Found!")

def delete_book():
    book_id = input("Enter Book ID to Delete: ")

    if book_id in library:
        del library[book_id]
        print("Book Deleted Successfully!")
    else:
        print("Book Not Found!")

while True:
    print("\n====== Library Resource Management System ======")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        delete_book()
    elif choice == "7":
        print("Thank You!")
        break
    else:
        print("Invalid Choice! Please Try Again.")