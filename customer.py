import csv
from datetime import date
from books import Book
from orders import Order
from book_requests import request_book, check_request_status


class Customer:
    """Represents a registered Uhuru Bookstore member."""

    def __init__(self, membership_id, name, registration_date):
        self.membership_id = membership_id
        self.name = name
        self.registration_date = registration_date

    @classmethod
    def load_customers(cls):
        """Loads registered customers from the CSV file."""
        customers = {}

        with open("data/customers.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                membership_id = row["membership_id"]

                customers[membership_id] = cls(
                    membership_id,
                    row["name"],
                    row["registration_date"]
                )

        return customers

    @classmethod
    def check_customer(cls, membership_id):
        """Checks whether a membership ID exists."""

        customers = cls.load_customers()

        if membership_id in customers:
            return customers[membership_id]
        else:
            print("Membership ID not found.")
            return None

    @classmethod
    def register_customer(cls, name):
        """Registers a new bookstore member."""

        customers = cls.load_customers()

        if not name.strip():
            print("Customer name cannot be empty.")
            return None

        if customers:
            last_id = max(int(mid[1:]) for mid in customers)
            membership_id = f"M{last_id + 1:03d}"
        else:
            membership_id = "M001"

        registration_date = date.today().isoformat()

        with open("data/customers.csv", "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([membership_id, name, registration_date])

        print("Registration successful!")
        print(f"Your membership ID is: {membership_id}")

        return cls(membership_id, name, registration_date)

    def view_membership_details(self):
        """Displays the current customer's membership information."""

        print("\n--- Membership Details ---")
        print(f"Membership ID: {self.membership_id}")
        print(f"Name: {self.name}")
        print(f"Registration date: {self.registration_date}")

    def customer_terminal(self):
        """Displays the customer terminal menu."""

        print(f"Welcome {self.name} to Uhuru Bookstore.")
        print("Select an option from the menu below.")

        menu_options = {
            1: "Browse all books",
            2: "Browse books by category",
            3: "Search for a book",
            4: "Place an order",
            5: "View order history",
            6: "Request a book",
            7: "Check book request status",
            8: "View membership details",
            9: "Exit"
        }

        for number, description in menu_options.items():
            print(f"{number}. {description}")

        while True:
            print("\n--- Customer Menu ---")

            for number, description in menu_options.items():
                print(f"{number}. {description}")

            selected_option = input("Please select an option: ")

            if selected_option == "9":
                print("Thank you for visiting Uhuru Bookstore.")
                break

            elif selected_option == "1":
                Book.browse_books()

            elif selected_option == "2":
                Book.browse_by_category()

            elif selected_option == "3":
                Book.search_books()

            elif selected_option == "4":
                order = Order(self.membership_id)
                order.order_terminal()

            elif selected_option == "5":
                Order.view_order_history(self.membership_id)
                input("Press Enter to return to the menu...")

            elif selected_option == "6":
                request_book(self.membership_id)
                input("Press Enter to return to the menu...")

            elif selected_option == "7":
                check_request_status(self.membership_id)
                input("Press Enter to return to the menu...")

            elif selected_option == "8":
                self.view_membership_details()

            elif selected_option.isdigit() and int(selected_option) in menu_options:
                option = int(selected_option)
                print(f"You have selected: {menu_options[option]}")

            else:
                print("Invalid option. Please try again.")
