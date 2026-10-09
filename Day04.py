def main():
    x = float(input("What is x?"))
    y = float(input("What is y?"))
    print(add(x, y))
    print(subtract(x, y))
    print(multiply(x, y))
    print(divide(x, y))



def add(x, y):
    return round(x + y, 2)


def subtract(x, y):
    return round(x - y, 2)

def multiply(x, y):
    return round(x * y, 2)

def divide(x, y):
    return round(x / y, 5)

main()
    
    