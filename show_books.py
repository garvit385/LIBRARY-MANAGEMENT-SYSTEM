from utils import books

def show_books():
    print("Books in the library:")

    if len(books) == 0:
        print("No books available")
    else:
        for book in books:
            print(book)