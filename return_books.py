from utils import books, issued_books

def return_books():
    name = input("Enter book name: ")

    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("Book returned successfully")
    else:
        print("Book was not issued")