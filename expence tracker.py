expenses = []

def add_expense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    
    expense = {
        "name": name,
        "amount": amount
    }
    
    expenses.append(expense)
    print("Expense added successfully!\n")


def view_expenses():
    if len(expenses) == 0:
        print("No expenses found\n")
    else:
        print("\nYour Expenses:")
        for expense in expenses:
            print(expense["name"], "-", expense["amount"])
        print()


def total_expense():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    
    print("Total Expense:", total)
    print()


while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice\n")