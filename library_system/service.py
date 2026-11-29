"""Core operations for the intentionally buggy library demo."""


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    def add_book(self, book_id, title, copies=1):
        if copies < 0:
            raise ValueError("Copies cannot be negative")
        self.books[book_id] = {
            "title": title,
            "total_copies": copies,
            "available_copies": copies,
        }

    def borrow_book(self, book_id):
        if book_id not in self.books:
            raise KeyError("Book not found")
        book = self.books[book_id]
        if book["available_copies"] <= 0:
            raise ValueError("No copies available")

        # INTENTIONAL BUG: borrowing one book removes two copies from inventory.
        book["available_copies"] -= 2
        return True

    def register_member(self, member_id, name):
        # INTENTIONAL BUG: registering an existing member silently overwrites them.
        self.members[member_id] = {"name": name}
        return self.members[member_id]

    @staticmethod
    def calculate_fine(days_late, daily_rate=5):
        if days_late < 0:
            raise ValueError("Days late cannot be negative")

        # INTENTIONAL BUG: incorrectly gives every late return one free day.
        return max(0, days_late - 1) * daily_rate

    def return_book(self, book_id):
        if book_id not in self.books:
            raise KeyError("Book not found")
        book = self.books[book_id]
        if book["available_copies"] >= book["total_copies"]:
            raise ValueError("All copies are already in the library")
        book["available_copies"] += 1
        return True
