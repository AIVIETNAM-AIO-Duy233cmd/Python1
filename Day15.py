while True:
    try:
        x = int(input("Viet chuong trinh nhap so: "))
    except ValueError:
        print("Please enter a valid number. ")
    else:
        print("You entered:", x)
        break