import csv
import pandas as pd
from datetime import datetime
from books import Book
from inventory import Inventory


class Order:
    """Manages customer orders at Uhuru Bookstore."""

    def __init__(self, membership_id):
        self.membership_id = membership_id
        self.items = {}
        self.total_amount = 0
        self.order_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.order_status = "Pending"
        self.books = Book.load_books()
        self.inventory = Inventory()

    def shopping_cart(self, book_id, quantity):
        """Adds a book to the customer's shopping cart."""

        if book_id not in self.books:
            print("Book ID not found.")
            return

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        existing_quantity = self.items.get(book_id, 0)
        requested_quantity = existing_quantity + quantity

        if not self.inventory.check_availability(book_id, requested_quantity):
            print("Insufficient stock available.")
            return

        self.items[book_id] = requested_quantity

        print(f"{self.books[book_id].title} added to cart.")

    def remove_book(self, book_id):
        """Removes a book from the shopping cart."""

        if book_id in self.items:
            del self.items[book_id]
            print("Book removed from cart.")
        else:
            print("Book not found in cart.")

    def calculate_total(self):
        """Calculates the total cost of the order."""

        self.total_amount = 0

        for book_id, quantity in self.items.items():
            price = self.books[book_id].selling_price
            self.total_amount += price * quantity

        return self.total_amount

    def view_cart(self):
        """Displays the customer's shopping cart."""

        if not self.items:
            print("Your shopping cart is empty.")
            return

        print("\n--- Shopping Cart ---")

        for book_id, quantity in self.items.items():
            book = self.books[book_id]
            subtotal = book.selling_price * quantity

            print(f"{book_id} | {book.title}")
            print(f"Quantity: {quantity}")
            print(f"Unit price: KES {book.selling_price}")
            print(f"Subtotal: KES {subtotal}")
            print("-" * 40)

        print(f"Total amount: KES {self.calculate_total()}")

    def generate_id(self, file_path, id_column, prefix):
        """Generates a unique ID for a new record."""

        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            existing_ids = []

            for row in reader:
                existing_ids.append(int(row[id_column][1:]))

        if existing_ids:
            next_id = max(existing_ids) + 1
        else:
            next_id = 1

        return f"{prefix}{next_id:03d}"

    def process_payment(self):
        """Processes a simulated customer payment."""

        print("\n--- Payment Methods ---")
        print("1. Cash")
        print("2. M-Pesa")
        print("3. Card")

        payment_methods = {
            "1": "Cash",
            "2": "M-Pesa",
            "3": "Card"
        }

        selected_method = input("Select payment method: ")

        if selected_method not in payment_methods:
            print("Invalid payment method.")
            return None

        payment_method = payment_methods[selected_method]

        print(f"Amount payable: KES {self.calculate_total()}")

        confirmation = input(
            "Confirm payment (yes/no): "
        ).strip().lower()

        if confirmation != "yes":
            print("Payment cancelled.")
            return None

        print("Simulated payment successful.")

        return payment_method

    def save_order(self, payment_method):
        """Saves the order, order items and payment records."""

        self.order_id = self.generate_id(
            "data/orders.csv", "order_id", "O"
        )

        self.transaction_id = self.generate_id(
            "data/transactions.csv", "transaction_id", "T"
        )

        self.order_date = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        self.order_status = "Pending"

        with open("data/orders.csv", "a", newline="",
                  encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                self.order_id,
                self.membership_id,
                self.order_date,
                self.total_amount,
                self.order_status
            ])

        with open("data/order_items.csv", "a", newline="",
                  encoding="utf-8") as file:
            writer = csv.writer(file)

            for book_id, quantity in self.items.items():
                book = self.books[book_id]

                writer.writerow([
                    self.order_id,
                    book_id,
                    quantity,
                    book.selling_price,
                    book.cost_price
                ])

        with open("data/transactions.csv", "a", newline="",
                  encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                self.transaction_id,
                self.order_id,
                self.total_amount,
                payment_method,
                "Paid",
                self.order_date
            ])

    def generate_receipt(self, payment_method):
        """Displays the customer's payment receipt."""

        print("\n" + "=" * 45)
        print("       UHURU BOOKSTORE RECEIPT")
        print("=" * 45)

        print(f"Order ID: {self.order_id}")
        print(f"Transaction ID: {self.transaction_id}")
        print(f"Membership ID: {self.membership_id}")
        print(f"Date: {self.order_date}")

        print("-" * 45)

        for book_id, quantity in self.items.items():
            book = self.books[book_id]
            subtotal = book.selling_price * quantity

            print(f"{book.title} x {quantity}")
            print(f"KES {subtotal}")

        print("-" * 45)
        print(f"Total paid: KES {self.total_amount}")
        print(f"Payment method: {payment_method}")
        print("Payment status: Paid (Simulated)")
        print("Thank you for shopping at Uhuru Bookstore!")
        print("=" * 45)

    def checkout(self):
        """Confirms the order and completes the purchase."""

        if not self.items:
            print("Your shopping cart is empty.")
            return False

        self.inventory = Inventory()

        for book_id, quantity in self.items.items():
            if not self.inventory.check_availability(
                book_id, quantity
            ):
                print(f"Insufficient stock for {book_id}.")
                return False

        self.view_cart()

        payment_method = self.process_payment()

        if payment_method is None:
            return False

        self.save_order(payment_method)

        for book_id, quantity in self.items.items():
            self.inventory.inventory[book_id] -= quantity

        self.inventory.save_inventory()

        self.generate_receipt(payment_method)

        self.items.clear()
        self.total_amount = 0

        return True

    @classmethod
    def update_order_status(cls):
        """Allows employees to update order status."""

        orders = pd.read_csv("data/orders.csv")

        if orders.empty:
            print("No orders available.")
            return

        print(orders.to_string(index=False))

        order_id = input("Enter order ID: ").strip().upper()

        if order_id not in orders["order_id"].values:
            print("Order ID not found.")
            return

        statuses = {
            "1": "Pending",
            "2": "Processing",
            "3": "Completed"
        }

        for number, status in statuses.items():
            print(f"{number}. {status}")

        selected_status = input("Select new status: ")

        if selected_status not in statuses:
            print("Invalid status.")
            return

        orders.loc[
            orders["order_id"] == order_id,
            "order_status"
        ] = statuses[selected_status]

        orders.to_csv("data/orders.csv", index=False)

        print("Order status updated successfully.")

    @classmethod
    def view_order_history(cls, membership_id):
        orders = pd.read_csv("data/orders.csv")

        customer_orders = orders[
            orders["membership_id"] == membership_id
        ]

        if customer_orders.empty:
            print("You have no previous orders.")
            return

        print("\n--- Your Order History ---")
        print(customer_orders.to_string(index=False))

    @classmethod
    def view_all_orders(cls):
        """Displays all customer orders."""

        orders = pd.read_csv("data/orders.csv")

        if orders.empty:
            print("No orders have been recorded.")
            return

        print("\n--- All Customer Orders ---")
        print(orders.to_string(index=False))

    def order_terminal(self):
        """Allows customers to manage and purchase books."""

        menu_options = {
            1: "Add book to cart",
            2: "Remove book from cart",
            3: "View shopping cart",
            4: "Checkout",
            5: "Cancel order"
        }

        while True:
            print("\n--- Order Menu ---")

            for number, description in menu_options.items():
                print(f"{number}. {description}")

            selected_option = input("Select an option: ")
            
            if selected_option == "1":
                book_id = input("Enter book ID: ").strip().upper()

                try:
                    quantity = int(input("Enter quantity: "))
                    self.shopping_cart(book_id, quantity)

                except ValueError:
                    print("Please enter a valid quantity.")

            elif selected_option == "2":
                book_id = input("Enter book ID: ").strip().upper()
                self.remove_book(book_id)

            elif selected_option == "3":
                self.view_cart()
                input("Press Enter to return to the menu...")

            elif selected_option == "4":
                if self.checkout():
                    break

                input("Press Enter to return to the menu...")

            elif selected_option == "5":
                print("Order cancelled.")
                break

            else:
                print("Invalid option. Please try again.")
