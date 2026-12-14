import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


class FinancialReports:
    """Manages financial analysis and sales reporting."""

    def __init__(self):
        self.transactions = pd.read_csv("data/transactions.csv")
        self.order_items = pd.read_csv("data/order_items.csv")
        self.books = pd.read_csv("data/books.csv")

        self.paid = self.transactions[
            self.transactions["payment_status"] == "Paid"
        ].copy()

        self.paid["transaction_date"] = pd.to_datetime(
            self.paid["transaction_date"]
        )

        self.sales = self.order_items.merge(
            self.paid[["order_id"]].drop_duplicates(),
            on="order_id"
        )

        self.sales = self.sales.merge(
            self.books[["book_id", "title", "category"]],
            on="book_id",
            how="left"
        )

        self.sales["revenue"] = (
            self.sales["quantity"] * self.sales["unit_price"]
        )

        self.sales["cost"] = (
            self.sales["quantity"] * self.sales["unit_cost"]
        )

        self.sales["gross_profit"] = (
            self.sales["revenue"] - self.sales["cost"]
        )

    def financial_summary(self):
        """Displays the overall financial performance."""

        revenue = self.paid["amount"].sum()
        cost = self.sales["cost"].sum()
        profit = revenue - cost

        print("\n--- Financial Summary ---")
        print(f"Total revenue: KES {revenue:,.2f}")
        print(f"Cost of goods sold: KES {cost:,.2f}")
        print(f"Gross profit: KES {profit:,.2f}")
        print(f"Total transactions: {len(self.paid)}")
        print(f"Books sold: {self.sales['quantity'].sum()}")

    def daily_revenue(self):
        """Calculates today's revenue."""

        today = datetime.now().date()

        daily = self.paid[
            self.paid["transaction_date"].dt.date == today
        ]

        revenue = daily["amount"].sum()

        print(f"Today's revenue: KES {revenue:,.2f}")

    def monthly_revenue(self):
        """Displays monthly revenue."""

        monthly = self.paid.groupby(
            self.paid["transaction_date"].dt.to_period("M")
        )["amount"].sum()

        print("\n--- Monthly Revenue (KES) ---")
        print(monthly.to_string())

    def yearly_revenue(self):
        """Displays yearly revenue."""

        yearly = self.paid.groupby(
            self.paid["transaction_date"].dt.year
        )["amount"].sum()

        print("\n--- Yearly Revenue (KES) ---")
        print(yearly.to_string())

    def bestselling_books(self):
        """Ranks books according to quantities sold."""

        bestsellers = self.sales.groupby(
            ["book_id", "title"]
        )["quantity"].sum().sort_values(ascending=False)

        print("\n--- Bestselling Books ---")
        print(bestsellers.to_string())

    def category_sales(self):
        """Displays financial performance by category."""

        categories = self.sales.groupby("category")[
            ["quantity", "revenue", "gross_profit"]
        ].sum()

        print("\n--- Sales by Category ---")
        print(categories.to_string())

    def payment_breakdown(self):
        """Displays sales by payment method."""

        payments = self.paid.groupby("payment_method")[
            "amount"
        ].agg(["count", "sum"])

        print("\n--- Payment Method Breakdown ---")
        print(payments.to_string())

    def transaction_history(self):
        """Displays all recorded transactions."""

        print("\n--- Transaction History ---")
        print(self.transactions.to_string(index=False))

    def monthly_sales_graph(self):
        """Visualizes monthly revenue using a bar chart."""

        if self.paid.empty:
            print("No sales data available.")
            return

        monthly = self.paid.groupby(
            self.paid["transaction_date"].dt.to_period("M")
        )["amount"].sum()

        plt.figure(figsize=(10, 5))

        plt.bar(
            monthly.index.astype(str),
            monthly.values,
            color="steelblue"
        )

        plt.title("Uhuru Bookstore - Monthly Sales")
        plt.xlabel("Month")
        plt.ylabel("Revenue (KES)")
        plt.xticks(rotation=45)
        plt.grid(axis="y", alpha=0.3)
        plt.tight_layout()
        plt.show()

    def bestseller_graph(self):
        """Visualizes the five bestselling books."""

        if self.sales.empty:
            print("No sales data available.")
            return

        bestsellers = self.sales.groupby(
            "title"
        )["quantity"].sum().sort_values(
            ascending=False
        ).head(5)

        plt.figure(figsize=(10, 5))

        plt.barh(
            bestsellers.index,
            bestsellers.values,
            color="seagreen"
        )

        plt.title("Uhuru Bookstore - Top 5 Bestselling Books")
        plt.xlabel("Copies sold")
        plt.ylabel("Book title")
        plt.gca().invert_yaxis()
        plt.tight_layout()
        plt.show()

    def reports_terminal(self):
        """Displays the financial reporting menu."""

        if self.paid.empty:
            print("No sales have been recorded.")
            return

        menu_options = {
            "1": "Financial summary",
            "2": "Daily revenue",
            "3": "Monthly revenue",
            "4": "Yearly revenue",
            "5": "Bestselling books",
            "6": "Sales by category",
            "7": "Payment method breakdown",
            "8": "Transaction history",
            "9": "Monthly sales graph",
            "10": "Bestselling books graph",
            "11": "Exit"
        }

        while True:
            print("\n--- Financial Reports ---")

            for number, description in menu_options.items():
                print(f"{number}. {description}")

            option = input("Select an option: ")

            if option == "1":
                self.financial_summary()

            elif option == "2":
                self.daily_revenue()

            elif option == "3":
                self.monthly_revenue()

            elif option == "4":
                self.yearly_revenue()

            elif option == "5":
                self.bestselling_books()

            elif option == "6":
                self.category_sales()

            elif option == "7":
                self.payment_breakdown()

            elif option == "8":
                self.transaction_history()

            elif option == "9":
                self.monthly_sales_graph()

            elif option == "10":
                self.bestseller_graph()

            elif option == "11":
                break

            else:
                print("Invalid option.")

            input("Press Enter to return to the menu...")
