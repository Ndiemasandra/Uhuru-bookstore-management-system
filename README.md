# Uhuru-bookstore-management-system
The purpose of this system is to store customer, employee, book and transaction information in an accessible manner. It streamlines the process of decision making in regards to the financial aspect of the business, allows the implementation of updates in the business to be easily applied and finally elevating customer experience above the standard experience.

## Instructions for installation

For you to properly interact with the program kindly:  
1.Clone or download the repository into a folder  
2.Make sure python is installed on your computer  
3.Install pandas and matplotlib libraries  
4.Run the program through main.py  
## EXample of use
This program can be operated from two perspectives (the customer and the employee). To begin you can register yourself as a new member of Uhuru and a membership_id is generated
Once you enter the program you should see the customer terminal
<img width="420" height="361" alt="image" src="https://github.com/user-attachments/assets/6d7eb059-c498-4dd3-931d-1f76f45c63b5" />
From there you can choose from the menu displayed, you can search for a book, request one or even place an order and observe how the program behaves.  

You can as well run the program as an employee, I suggest you use employee_id E001, whose password is Uhuru@001, but you can as well choose another employee from the customer csv. Once the program loads, you should see something like this:
<img width="455" height="333" alt="image" src="https://github.com/user-attachments/assets/2fe228a1-9009-4a54-ac86-508e2fc60123" />  
Once the terminal loads you can decide to review your earlier request as a customer, change the status, view standing orders, look at the financial summary and finally exit.  

## List of Key features 

### Main Terminal — `Main.py`

- Role selection between customer, new customer and employee.
- Customer identification and registration.
- Employee authentication and redirection to the appropriate terminal.
- Menu-driven navigation.

### Customer Terminal

| Feature | Description | Python Module |
|---|---|---|
| Customer management | Customer registration, membership identification and membership details retrieval | `customer.py` |
| Book browsing | Display available books, prices and stock quantities | `books.py` |
| Book filtering and searching | Browse by category or search by title and author | `books.py` |
| Shopping cart | Add and remove books, validate quantities and calculate order totals | `orders.py` |
| Order processing | Process orders, simulate payments and generate receipts | `orders.py` |
| Stock availability | Validate requested quantities against available inventory | `inventory.py` |
| Order history | Retrieve previous orders and their current statuses | `orders.py` |
| Book requests | Submit requests and track their processing status | `book_requests.py` |

### Employee Terminal

| Feature | Description | Python Module |
|---|---|---|
| Employee authentication | Validate employee IDs and passwords | `employee.py` |
| Inventory monitoring | Retrieve current stock quantities | `inventory.py` |
| Inventory management | Update existing stock quantities | `inventory.py` |
| Book information management | Modify titles, authors, categories and prices | `inventory.py` |
| Order management | Retrieve customer orders and update order statuses | `orders.py` |
| Book request management | Review customer requests and update their processing statuses | `book_requests.py` |
| Financial reporting | Retrieve and analyse financial records | `financial_reports.py` |

### Financial Operations — `financial_reports.py`

This feature is accessible through the employee terminal and utilizes pandas and Matplotlib libraries to provide the following functionalities:

- Financial summaries, including total revenue, cost of goods sold and gross profit.
- Daily, monthly and yearly revenue analysis.
- Bestselling books analysis.
- Sales performance by book category.
- Payment method breakdown.
- Transaction history retrieval.
- Monthly revenue visualization using vertical bar charts.
- Top five bestselling books visualization using horizontal bar charts.
- ------Get creative, happy browsing & Uhuru is glad to have you-------------------



