import csv
import pandas as pd
from datetime import datetime


def request_book(membership_id):
    """Allows a customer to request a book."""

    requests = pd.read_csv("data/book_requests.csv")

    book_title = input("Enter book title: ").strip()
    author = input("Enter author: ").strip()

    if not book_title or not author:
        print("Title and author cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Invalid quantity.")
        return

    if requests.empty:
        request_id = "R001"
    else:
        last_id = max(
            int(rid[1:]) for rid in requests["request_id"]
        )
        request_id = f"R{last_id + 1:03d}"

    request_date = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open("data/book_requests.csv", "a",
              newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            request_id,
            membership_id,
            book_title,
            author,
            quantity,
            request_date,
            "Pending",
            "",
            ""
        ])

    print("Book request submitted successfully.")
    print(f"Your request ID is: {request_id}")


def check_request_status(membership_id):
    """Displays a customer's book requests."""

    requests = pd.read_csv("data/book_requests.csv")

    customer_requests = requests[
        requests["membership_id"] == membership_id
    ]

    if customer_requests.empty:
        print("You have no book requests.")
        return

    columns = [
        "request_id",
        "book_title",
        "author",
        "quantity",
        "request_status"
    ]

    print("\n--- Your Book Requests ---")
    print(customer_requests[columns].to_string(index=False))


def manage_book_requests(employee_id):
    """Allows employees to review and update requests."""

    requests = pd.read_csv(
        "data/book_requests.csv",
        keep_default_na=False
    )

    if requests.empty:
        print("No book requests available.")
        return

    print("\n--- Customer Book Requests ---")
    print(requests.to_string(index=False))

    request_id = input(
        "Enter request ID or exit: "
    ).strip().upper()

    if request_id == "EXIT":
        return

    if request_id not in requests["request_id"].values:
        print("Request ID not found.")
        return

    statuses = {
        "1": "Pending",
        "2": "Approved",
        "3": "Ordered",
        "4": "Available",
        "5": "Completed",
        "6": "Declined"
    }

    for number, status in statuses.items():
        print(f"{number}. {status}")

    selected_status = input("Select new status: ")

    if selected_status not in statuses:
        print("Invalid status.")
        return

    new_status = statuses[selected_status]
    condition = requests["request_id"] == request_id

    requests.loc[condition, "request_status"] = new_status
    requests.loc[condition, "employee_id"] = employee_id

    if new_status in ["Completed", "Declined"]:
        requests.loc[condition, "resolution_date"] = (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    else:
        requests.loc[condition, "resolution_date"] = ""

    requests.to_csv("data/book_requests.csv", index=False)

    print("Book request updated successfully.")
    print(f"New status: {new_status}")
