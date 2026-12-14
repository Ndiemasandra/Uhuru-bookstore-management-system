import csv
from orders import Order
from inventory import Inventory
from inventory import update_book_information
from book_requests import manage_book_requests
from financial_reports import FinancialReports

def load_employees():
    employees = {}

    with open("data/employees.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            employees[row["employee_id"]] = {
                "name": row["name"],
                "password": row["password"]
            }

    return employees

def employee_terminal(employee_id, password):
    employees = load_employees()

    if employee_id in employees:
        if employees[employee_id]["password"] == password:
            print(
                f"Welcome Employee {employee_id} to the Uhuru Bookstore Employee Terminal.")
            print("Select an option from the menu below to proceed.")
        else:
            print("Invalid password.")
            return
    else:
        print("Employee ID not found.")
        return

    menu_options = {
        1: "Check inventory",
        2: "View sales reports",
        3: "Update inventory",
        4: "Update book information",
        5: "Check existing book requests",
        6: "Check orders",
        7: "Update order status",
        8: "Exit"
    }

    for number, description in menu_options.items():
        print(f"{number}. {description}")

    while True:
        selected_option = input("Please select an option: ")

        if selected_option == "8":
            print("Logging out...")
            break

        elif selected_option == "1":
            inventory = Inventory()
            inventory.check_inventory()

        elif selected_option == "2":
            reports = FinancialReports()
            reports.reports_terminal()

        elif selected_option == "3":
            book_id = input("Enter the book ID: ").strip().upper()
            new_quantity = input("Enter the new quantity: ")
            if new_quantity.isdigit():
                 inventory = Inventory()
                 inventory.update_inventory(book_id, int(new_quantity))
            else:
                 print("Please enter a valid quantity.")

        elif selected_option == "4":
            book_id = input("Enter the book ID: ").strip().upper()
            field = input(
                "Enter the field to update (title, author, category, selling_price, cost_price): ").strip().lower()
            new_value = input("Enter the new value: ")
            update_book_information(book_id, field, new_value)

        elif selected_option == "5":
            manage_book_requests(employee_id)
            input("Press Enter to return to the menu...")

        elif selected_option == "6":
            Order.view_all_orders()
            input("Press Enter to return to the menu...")

        elif selected_option == "7":
            Order.update_order_status()
            input("Press Enter to return to the menu...")
            
        elif selected_option.isdigit() and int(selected_option) in menu_options:
            option = int(selected_option)
            print(f"You have selected: {menu_options[option]}")

        else:
            print("Invalid option. Please try again.")
