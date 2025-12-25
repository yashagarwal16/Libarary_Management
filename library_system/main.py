from auth.auth_manager import AuthManager
from models.library import Library
from models.books import Book
from exceptions.custom_exceptions import (
    ValidationError,
    AuthenticationError,
    AuthorizationError,
    DuplicateUserError,
    UserNotFoundError,
    InactiveUserError
)


def main():
    print("=== Program Started ===")  # DEBUG LINE (you should see this)

    auth = AuthManager()
    library = Library()
    current_user = None

    while True:
        try:
            if not current_user:
                print("\n=== LIBRARY SYSTEM ===")
                print("1. Register")
                print("2. Login")
                print("3. Exit")

                choice = input("Choose option: ")

                if choice == "1":
                    username = input("Username: ")
                    password = input("Password: ")
                    role = input("Role (admin/member): ").lower()

                    user = auth.register_user(username, password, role)
                    print(f"User '{user.username}' registered successfully.")

                elif choice == "2":
                    username = input("Username: ")
                    password = input("Password: ")

                    current_user = auth.login_user(username, password)
                    print(f"Welcome {current_user.username}!")

                elif choice == "3":
                    print("Goodbye!")
                    break

                else:
                    print("Invalid option")

            else:
                print(f"\n=== Logged in as {current_user.username} ===")
                print("1. Add Book")
                print("2. Remove Book")
                print("3. Borrow Book")
                print("4. Return Book")
                print("5. View Books")
                print("6. Logout")

                choice = input("Choose option: ")

                if choice == "1":
                    book_id = input("Book ID: ")
                    title = input("Title: ")
                    author = input("Author: ")

                    book = Book(book_id, title, author)
                    library.add_book(current_user, book)
                    print("Book added successfully.")

                elif choice == "2":
                    book_id = input("Book ID: ")
                    library.remove_book(current_user, book_id)
                    print("Book removed successfully.")

                elif choice == "3":
                    book_id = input("Book ID: ")
                    library.borrow_book(current_user, book_id)
                    print("Book borrowed successfully.")

                elif choice == "4":
                    book_id = input("Book ID: ")
                    library.return_book(current_user, book_id)
                    print("Book returned successfully.")

                elif choice == "5":
                    books = library.list_books()
                    if not books:
                        print("No books available.")
                    for book in books:
                        print(book)

                elif choice == "6":
                    current_user = None
                    print("Logged out.")

                else:
                    print("Invalid option")

        except (
            ValidationError,
            AuthenticationError,
            AuthorizationError,
            DuplicateUserError,
            UserNotFoundError,
            InactiveUserError,
            Exception,
        ) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
