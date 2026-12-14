import csv

class Inventory:
    """Manages stock at Uhuru Bookstore."""

    def __init__(self):
        self.file_path = "data/inventory.csv"
        self.inventory = self.load_inventory()

    def load_inventory(self):
        """Loads stock quantities from the CSV file."""
        inventory = {}

        with open(self.file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                inventory[row["book_id"]] = int(row["quantity"])

        return inventory

    def check_inventory(self):
        """Displays books and their stock quantities."""

        with open("data/books.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                book_id = row["book_id"]
                quantity = self.inventory.get(book_id, 0)

                print(f"{book_id} | {row['title']} | Quantity: {quantity}")

    def save_inventory(self):
        """Saves inventory changes to the CSV file."""

        with open(self.file_path, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["book_id", "quantity"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()

            for book_id, quantity in self.inventory.items():
                writer.writerow({
                    "book_id": book_id,
                    "quantity": quantity
                })

    def update_inventory(self, book_id, new_quantity):
        """Updates the stock quantity of a book."""

        if book_id not in self.inventory:
            print("Book ID not found.")
            return

        if new_quantity < 0:
            print("Quantity cannot be negative.")
            return

        self.inventory[book_id] = new_quantity
        self.save_inventory()

        print(f"Inventory updated for {book_id}.")
        print(f"New quantity: {new_quantity}")

    def check_availability(self, book_id, quantity):
        """Checks whether sufficient stock is available."""

        if book_id not in self.inventory or quantity <= 0:
            return False

        return self.inventory[book_id] >= quantity



def load_books():
    books = {}

    with open("data/books.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            books[row["book_id"]] = {
                "title": row["title"],
                "author": row["author"],
                "category": row["category"],
                "selling_price": int(row["selling_price"]),
                "cost_price": int(row["cost_price"])
            }

    return books

def update_book_information(book_id, field, new_value):
    books = load_books()

    if book_id in books:
        if field in books[book_id]:

            if field in ["selling_price", "cost_price"]:
                try:
                    new_value = int(new_value)
                except ValueError:
                    print("Please enter a valid price.")
                    return

                if new_value < 0:
                    print("Price cannot be negative.")
                    return

            books[book_id][field] = new_value

            with open("data/books.csv", "w", newline="", encoding="utf-8") as file:
                fieldnames = [
                    "book_id",
                    "title",
                    "author",
                    "category",
                    "selling_price",
                    "cost_price"
                ]

                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()

                for current_book_id, details in books.items():
                    writer.writerow({"book_id": current_book_id, **details})

            print(f"Book {book_id}: {field} updated successfully to {new_value}.")

        else:
            print("Invalid book attribute.")

    else:
        print("Book ID not found.")