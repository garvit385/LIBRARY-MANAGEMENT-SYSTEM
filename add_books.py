from utils import books

def add_books():
    name = input("Enter book name: ")
    books.append(name)
    print("Book added successfully")