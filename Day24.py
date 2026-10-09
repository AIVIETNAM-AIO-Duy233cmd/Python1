class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Task:
    def __init__(self, title, completed):
        self.title = title
        self.completed = completed

def main():
    user = get_user()
    print(f"{user.name} has the email ({user.email})") 
    product = get_product()
    print(f"{product.name} costs ${product.price}")
    task = get_task()
    print(f"{task.title} is {'completed' if task.completed else 'not completed'}")

def get_user():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    return User(name, email)

def get_product():
    name = input("Enter the product name: ")
    price = float(input("Enter the product price: "))
    return Product(name, price)

def get_task():
    title = input("Enter the task title: ")
    completed = input("Is the task completed? (yes/no): ").lower() == "yes"
    return Task(title, completed)

if __name__ == "__main__":
    main()