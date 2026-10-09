import os

expenses = []

def add_expense():
    name = input("Nhap ten : " )

    try:
        price = int(input("Nhap so tien: "))

        if price <= 0:
            print("So tien phai lon hon 0")
            return

        expense = {
            "name": name,
            "price": price
        }

        expenses.append(expense)

    except ValueError:
        print("Nhap lai chi phi")
    else:
        print("Da them thanh cong!")

def view_expenses():
     for expense in range(len(expenses)):
                print(expense + 1, expenses[expense] )

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["price"]
    return total
    


def main():
    while True:
        print("--Expense Tracker--")
        print("1.Add Expense ")
        print("2.View Expenses ")
        print("3.Total Expense ")
        print("4.Exit ")

        try:
            c = int(input("Chon: "))

            if c == 1:
                add_expense()

            elif c == 2:
                view_expenses()

            elif c == 3:
                 print("Total expense:", calculate_total(expenses))

            elif c == 4:
                print("Goodbye!")
                break

            else:
                print("Vui lòng chọn từ 1 đến 4!")

        except ValueError:
            print("Vui lòng nhập số!")

main()

