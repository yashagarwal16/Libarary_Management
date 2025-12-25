from auth.permissions import (
    check_permission,
    ADD_BOOK,
    REMOVE_BOOK,
    BORROW_BOOK,
    RETURN_BOOK
)

from exceptions.custom_exceptions import (
    BookNotFoundError,
    AuthorizationError,
)

from utils.logger import get_logger

logger = get_logger(__name__)


class Library:
    

    def __init__(self):
        self._books = {}          # book_id -> Book
        self._borrow_records = {} # book_id -> username

    # ---------- ADMIN OPERATIONS ----------

    def add_book(self, user, book):
        check_permission(user, ADD_BOOK)

        if book.book_id in self._books:
            raise Exception("Book already exists")
        
        self._books[book.book_id] = book
        logger.info(f"Book added: {book.book_id} by admin {user.username}")

    def remove_book(self, user, book_id):
        check_permission(user, REMOVE_BOOK)

        if book_id not in self._books:
            raise BookNotFoundError("Book not found")

        if book_id in self._borrow_records:
            raise Exception("Cannot remove a borrowed book")

        del self._books[book_id]

    # ---------- MEMBER OPERATIONS ----------

    def borrow_book(self, user, book_id):
        check_permission(user, BORROW_BOOK)

        if book_id not in self._books:
            raise BookNotFoundError("Book not found")

        book = self._books[book_id]

        if not book.is_available:
            raise Exception("Book already borrowed")

        book.mark_borrowed()
        self._borrow_records[book_id] = user.username
        logger.info(f"Book borrowed: {book_id} by {user.username}")


    def return_book(self, user, book_id):
        check_permission(user, RETURN_BOOK)

        if book_id not in self._borrow_records:
            raise Exception("Book is not borrowed")

        if self._borrow_records[book_id] != user.username:
            raise AuthorizationError("You did not borrow this book")

        book = self._books[book_id]
        book.mark_returned()
        del self._borrow_records[book_id]
        logger.info(f"Book returned: {book_id} by {user.username}")


    # ---------- SAFE OPERATIONS ----------

    def list_books(self):
        return list(self._books.values())



