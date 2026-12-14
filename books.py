import csv
from inventory import Inventory


class Book:
    """Represents a book in the Uhuru Bookstore catalogue."""

    def __init__(self, book_id, title, author, category,
                 selling_price, cost_price):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.selling_price = selling_price
        self.cost_price = cost_price

    @classmethod
    def load_books(cls):
        """Loads book records from the CSV file."""
        books = {}

        with open("data/books.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                book_id = row["book_id"]

                books[book_id] = cls(
                    book_id,
                    row["title"],
                    row["author"],
                    row["category"],
                    int(row["selling_price"]),
                    int(row["cost_price"])
                )

        return books

    def display_details(self, quantity):
        """Displays book information and stock availability."""

        print(f"\nBook ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Category: {self.category}")
        print(f"Price: KES {self.selling_price}")

        if quantity > 0:
            print(f"Available stock: {quantity}")
        else:
            print("Out of stock")

    @classmethod
    def browse_books(cls):
        """Displays all books in the catalogue."""

        books = cls.load_books()
        inventory = Inventory().inventory

        for book_id, book in books.items():
            quantity = inventory.get(book_id, 0)
            book.display_details(quantity)

    @classmethod
    def browse_by_category(cls):
        """Displays books belonging to a selected category."""

        books = cls.load_books()
        inventory = Inventory().inventory

        categories = sorted({book.category for book in books.values()})

        print("\nAvailable categories:")

        for category in categories:
            print(category)

        selected_category = input("Enter category: ").strip().lower()
        found = False

        for book_id, book in books.items():
            if book.category.lower() == selected_category:
                book.display_details(inventory.get(book_id, 0))
                found = True

        if not found:
            print("Category not found.")

    @classmethod
    def search_books(cls):
        """Searches for books by title or author."""

        books = cls.load_books()
        inventory = Inventory().inventory

        search_term = input("Enter book title or author: ").strip().lower()

        if not search_term:
            print("Please enter a search term.")
            return

        found = False

        for book_id, book in books.items():
            if search_term in book.title.lower() or search_term in book.author.lower():
                book.display_details(inventory.get(book_id, 0))
                found = True

        if not found:
            print("No matching books found.")

    