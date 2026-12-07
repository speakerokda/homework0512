class Book:
    def __init__(self, inventory_id, title):
        if not inventory_id:
            raise ValueError("inventory_id обязателен")
        self.inventory_id = inventory_id
        self.title = title


class Reader:
    def __init__(self, reader_id, name):
        if not reader_id:
            raise ValueError("reader_id обязателен")
        self.reader_id = reader_id
        self.name = name
        self._borrowed = []

    @property
    def borrowed_books(self):
        return list(self._borrowed)

    def _add_borrowed(self, book):
        self._borrowed.append(book)

    def _remove_borrowed(self, book):
        self._borrowed.remove(book)


class Library:
    def __init__(self):
        self._books = {}
        self._readers = {}
        self._loans = {}

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("Можно добавить только Book")
        if book.inventory_id in self._books:
            raise ValueError(f"Книга {book.inventory_id} уже зарегистрирована")
        self._books[book.inventory_id] = book

    def register_reader(self, reader):
        if not isinstance(reader, Reader):
            raise TypeError("Можно зарегистрировать только Reader")
        if reader.reader_id in self._readers:
            raise ValueError(f"Читатель {reader.reader_id} уже зарегистрирован")
        self._readers[reader.reader_id] = reader

    def lend_book(self, inventory_id, reader_id):
        book = self._books.get(inventory_id)
        if book is None:
            raise KeyError(f"Книга {inventory_id} не зарегистрирована")
        reader = self._readers.get(reader_id)
        if reader is None:
            raise KeyError(f"Читатель {reader_id} не зарегистрирован")
        if inventory_id in self._loans:
            raise ValueError(f"Книга {inventory_id} уже выдана")
        self._loans[inventory_id] = reader_id
        reader._add_borrowed(book)

    def return_book(self, inventory_id, reader_id):
        book = self._books.get(inventory_id)
        if book is None:
            raise KeyError(f"Книга {inventory_id} не зарегистрирована")
        holder = self._loans.get(inventory_id)
        if holder is None:
            raise ValueError(f"Книга {inventory_id} не выдана")
        if holder != reader_id:
            raise ValueError(
                f"Книгу {inventory_id} держит {holder}, а не {reader_id}"
            )
        del self._loans[inventory_id]
        self._readers[reader_id]._remove_borrowed(book)
        return book

    def available_books(self):
        return [book for inv_id, book in self._books.items()
                if inv_id not in self._loans]