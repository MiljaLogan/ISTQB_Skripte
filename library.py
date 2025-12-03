
class Library:
    def __init__(self):
        """erstellt leere Bibliothek"""
        self._books = {}

    def book_count(self):
        """gibt die Anzahl der Bücher zurück"""
        return len(self._books)

    def add_book(self, book):
        """Fügt ein Buch zur Bibliothek hinzu"""
        self._books[book.isbn] = book

    def get_book(self, isbn):
        """Gibt ein Buch anhand der ISBN zurück"""
        return self._books.get(isbn)