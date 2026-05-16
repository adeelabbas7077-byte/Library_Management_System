"""
Library Management System – Unit Tests
Phase 2: Manual Testing (Python unittest Framework)

Test Cases Implemented: TC-001 to TC-017
Run with:  python -m pytest test_library.py -v
      or:  python -m unittest test_library -v
"""

import unittest
from unittest.mock import patch
from io import StringIO

# ──────────────────────────────────────────────────────────────────────────────
# Re-implementation of the LMS functions (copy from library.py)
# If the source file is importable, replace this block with:
#   from library import add_book, view_books, search_book, borrow_book, return_book, books
# ──────────────────────────────────────────────────────────────────────────────

books = []


def add_book():
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    try:
        quantity = int(input("Enter quantity: "))
        if quantity < 0:
            print("Quantity cannot be negative")
            return
    except Exception:
        print("Invalid quantity")
        return
    books.append({"title": title, "author": author, "quantity": quantity})
    print("Book added successfully")


def view_books():
    if len(books) == 0:
        print("No books available")
        return
    print("\nAvailable Books:\n")
    count = 1
    for book in books:
        print(count, ". Title:", book["title"])
        print("   Author:", book["author"])
        print("   Quantity:", book["quantity"])
        print()
        count += 1


def search_book():
    title = input("Enter book title to search: ")
    for book in books:
        if book["title"].lower() == title.lower():
            print("\nBook Found")
            print("Title:", book["title"])
            print("Author:", book["author"])
            print("Quantity:", book["quantity"])
            return
    print("Book not found")


def borrow_book():
    title = input("Enter book title to borrow: ")
    for book in books:
        if book["title"].lower() == title.lower():
            if book["quantity"] > 0:
                book["quantity"] -= 1
                print("Book borrowed successfully")
            else:
                print("Book is unavailable")
            return
    print("Book not found")


def return_book():
    title = input("Enter book title to return: ")
    for book in books:
        if book["title"].lower() == title.lower():
            book["quantity"] += 1
            print("Book returned successfully")
            return
    print("Book not found")


# ──────────────────────────────────────────────────────────────────────────────
# Helper
# ──────────────────────────────────────────────────────────────────────────────

def captured_output(func, inputs: list, *, module=__name__) -> str:
    """Run *func* while feeding *inputs* to input() and return all printed text."""
    with patch("builtins.input", side_effect=inputs), \
         patch("builtins.print", side_effect=lambda *a, **k: None) as mock_print:
        func()
        # Collect every string that was passed as the first positional arg to print()
        lines = []
        for call in mock_print.call_args_list:
            args = call[0]
            lines.append(" ".join(str(a) for a in args))
        return "\n".join(lines)


# ──────────────────────────────────────────────────────────────────────────────
# Test Suite
# ──────────────────────────────────────────────────────────────────────────────

class TestAddBook(unittest.TestCase):
    """Tests for add_book()"""

    def setUp(self):
        """Reset the global books list before every test."""
        books.clear()

    # TC-001 ─ Valid book with all fields
    def test_TC001_add_valid_book(self):
        """Add a book with valid title, author, and positive quantity."""
        with patch("builtins.input", side_effect=["Python 101", "Alice", "5"]):
            add_book()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0]["title"], "Python 101")
        self.assertEqual(books[0]["author"], "Alice")
        self.assertEqual(books[0]["quantity"], 5)

    # TC-002 ─ Zero quantity
    def test_TC002_add_book_zero_quantity(self):
        """Zero is a valid quantity; the book should be added."""
        with patch("builtins.input", side_effect=["Empty Book", "Bob", "0"]):
            add_book()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0]["quantity"], 0)

    # TC-003 ─ Negative quantity
    def test_TC003_add_book_negative_quantity(self):
        """Negative quantity must be rejected; books list stays empty."""
        output = captured_output(add_book, ["Bad Book", "Eve", "-1"])
        self.assertIn("Quantity cannot be negative", output)
        self.assertEqual(len(books), 0)

    # TC-004 ─ Non-integer quantity
    def test_TC004_add_book_invalid_quantity(self):
        """Non-numeric quantity must trigger 'Invalid quantity' and not add the book."""
        output = captured_output(add_book, ["Bad Book", "Eve", "abc"])
        self.assertIn("Invalid quantity", output)
        self.assertEqual(len(books), 0)

    # TC-005 ─ Multiple books
    def test_TC005_add_multiple_books(self):
        """Three books added sequentially must all appear in the list in order."""
        data = [
            ("Book A", "Author A", "1"),
            ("Book B", "Author B", "2"),
            ("Book C", "Author C", "3"),
        ]
        for title, author, qty in data:
            with patch("builtins.input", side_effect=[title, author, qty]):
                add_book()
        self.assertEqual(len(books), 3)
        self.assertEqual(books[0]["title"], "Book A")
        self.assertEqual(books[2]["quantity"], 3)


class TestViewBooks(unittest.TestCase):
    """Tests for view_books()"""

    def setUp(self):
        books.clear()

    # TC-006 ─ Empty library
    def test_TC006_view_empty_library(self):
        """view_books() must print 'No books available' when the list is empty."""
        output = captured_output(view_books, [])
        self.assertIn("No books available", output)

    # TC-007 ─ Library with books
    def test_TC007_view_books_with_entries(self):
        """view_books() must display title, author, and quantity for each book."""
        books.extend([
            {"title": "Python 101", "author": "Alice", "quantity": 3},
            {"title": "Data Science", "author": "Bob", "quantity": 1},
        ])
        output = captured_output(view_books, [])
        self.assertIn("Python 101", output)
        self.assertIn("Alice", output)
        self.assertIn("Data Science", output)
        self.assertIn("Bob", output)


class TestSearchBook(unittest.TestCase):
    """Tests for search_book()"""

    def setUp(self):
        books.clear()
        books.append({"title": "Python 101", "author": "Alice", "quantity": 4})

    # TC-008 ─ Exact case match
    def test_TC008_search_existing_book_exact_case(self):
        """Searching with exact title case should return the book details."""
        output = captured_output(search_book, ["Python 101"])
        self.assertIn("Book Found", output)
        self.assertIn("Python 101", output)

    # TC-009 ─ Case-insensitive match
    def test_TC009_search_case_insensitive(self):
        """Search must succeed regardless of title case."""
        output = captured_output(search_book, ["python 101"])
        self.assertIn("Book Found", output)

    # TC-010 ─ Book not found
    def test_TC010_search_nonexistent_book(self):
        """Searching for a title not in the library must print 'Book not found'."""
        output = captured_output(search_book, ["Unknown Book"])
        self.assertIn("Book not found", output)


class TestBorrowBook(unittest.TestCase):
    """Tests for borrow_book()"""

    def setUp(self):
        books.clear()

    # TC-011 ─ Borrow available book
    def test_TC011_borrow_available_book(self):
        """Borrowing a book with qty > 0 decrements quantity by 1."""
        books.append({"title": "Python 101", "author": "Alice", "quantity": 3})
        output = captured_output(borrow_book, ["Python 101"])
        self.assertIn("Book borrowed successfully", output)
        self.assertEqual(books[0]["quantity"], 2)

    # TC-012 ─ Borrow unavailable book (qty = 0)
    def test_TC012_borrow_unavailable_book(self):
        """Borrowing a book with qty = 0 must print 'Book is unavailable' and not change qty."""
        books.append({"title": "Python 101", "author": "Alice", "quantity": 0})
        output = captured_output(borrow_book, ["Python 101"])
        self.assertIn("Book is unavailable", output)
        self.assertEqual(books[0]["quantity"], 0)

    # TC-013 ─ Borrow non-existent book
    def test_TC013_borrow_nonexistent_book(self):
        """Borrowing a title not in the library must print 'Book not found'."""
        output = captured_output(borrow_book, ["Ghost Book"])
        self.assertIn("Book not found", output)

    # TC-014 ─ Case-insensitive borrow
    def test_TC014_borrow_case_insensitive(self):
        """Borrow must succeed with mixed-case title input."""
        books.append({"title": "Python 101", "author": "Alice", "quantity": 2})
        output = captured_output(borrow_book, ["python 101"])
        self.assertIn("Book borrowed successfully", output)
        self.assertEqual(books[0]["quantity"], 1)


class TestReturnBook(unittest.TestCase):
    """Tests for return_book()"""

    def setUp(self):
        books.clear()

    # TC-015 ─ Return a borrowed book
    def test_TC015_return_borrowed_book(self):
        """Returning a book increments its quantity by 1."""
        books.append({"title": "Python 101", "author": "Alice", "quantity": 2})
        output = captured_output(return_book, ["Python 101"])
        self.assertIn("Book returned successfully", output)
        self.assertEqual(books[0]["quantity"], 3)

    # TC-016 ─ Return non-existent book
    def test_TC016_return_nonexistent_book(self):
        """Returning a title not in the library must print 'Book not found'."""
        output = captured_output(return_book, ["Ghost Book"])
        self.assertIn("Book not found", output)

    # TC-017 ─ Case-insensitive return
    def test_TC017_return_case_insensitive(self):
        """Return must succeed with upper-case title input."""
        books.append({"title": "Python 101", "author": "Alice", "quantity": 1})
        output = captured_output(return_book, ["PYTHON 101"])
        self.assertIn("Book returned successfully", output)
        self.assertEqual(books[0]["quantity"], 2)


# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    unittest.main(verbosity=2)
