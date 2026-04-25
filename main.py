from add_books import add_books
from show_books import show_books
from issue_books import issue_books
from return_books import return_books

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Show Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_books()
    elif choice == "2":
        show_books()
    elif choice == "3":
        issue_books()
    elif choice == "4":
        return_books()
    elif choice == "5":
        print("Thank you for using Library Management System")
        break
    else:
        print("Invalid choice! Please try again.")