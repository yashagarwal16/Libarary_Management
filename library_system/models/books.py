from exceptions.custom_exceptions import TypeError
from utils.logger import get_logger

logger = get_logger(__name__)

class Book:
    def __init__(self,book_id,title,author,_is_available):
        if not isinstance(book_id,str) or not book_id.strip():
            raise TypeError("Book ID must be a non-empty string")
        if not isinstance(title, str) or not title.strip():
            raise TypeError("Title must be a non-empty string")
        if not isinstance(author, str) or not author.strip():
            raise TypeError("Author must be a non-empty string")

        self.book_id = book_id
        self.title = title
        self.author = author
        self._is_available = True

    def mark_borrowed(self):
        if not self._is_available:
            raise Exception("Book is already borrowed")
        self._is_available = False

    def mark_returned(self):
        self._is_available = True

    @property
    def is_available(self):
        return self._is_available

    def __str__(self):
        status = "Available" if self._is_available else "Borrowed"
        return f"[{self.book_id}] {self.title} by {self.author} ({status})"

    def __repr__(self):
        return (
            f"Book(book_id='{self.book_id}', "
            f"title='{self.title}', "
            f"author='{self.author}', "
            f"available={self._is_available})"
        )

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.book_id == other.book_id    