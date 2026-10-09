def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total


expenses = []

while True:
    print("1. Add expense")
    print("2. View expenses")
    print("3. Total expense")
    print("4. Exit")
    option = input("Choose your option: ")

    if option == "1":
        try:
            name = input("Expense: ")
            amount = float(input("amount:"))
            expense = {
                "name": name,
                "amount": amount
            }
            expenses.append(expense)
            print("Accept! ")
        except ValueError:
            print("Please enter a number.")
    elif option == "2":
        print(expenses)
    elif option == "3":
        print("Total expense:", calculate_total(expenses))
    elif option == "4":
        break
    else:
        print("Invalid option.")