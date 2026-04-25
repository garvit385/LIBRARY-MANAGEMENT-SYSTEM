from utils import books, issued_books

def issue_books():
    name = input("Enter book name: ")

    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("Book issued successfully")
    else:
        print("Book not available")