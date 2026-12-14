from employee import employee_terminal
from customer import Customer

X = "customer"
y = "employee"
z = "new customer"

print(
    f"Welcome to Uhuru Bookstore, please select your role: {X} or {y} or {z}")

while True:
    person = input("Please enter your role: ").strip().lower()

    if person == X:
        membership_id = input(
            "Uhuru is glad to have you. Please enter your membership number: ").strip().upper()
        customer = Customer.check_customer(membership_id)

        if customer is not None:
            customer.customer_terminal()

    elif person == y:
        employee_id = input(
            "We are glad to have you. Please enter your employee ID: ")
        password = input("Please enter your password: ")
        employee_terminal(employee_id, password)

    elif person == z:
        name = input("Uhuru is happy to see you. Kindly enter your name: ")
        customer = Customer.register_customer(name)
        if customer is not None:
            customer.customer_terminal()

    elif person == "exit":
        break

    else:
        print("Kindly select a valid role to proceed")
