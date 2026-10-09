import re


email = input("Enter your email address: ").strip()

if re.search(r"^\w+@(\w+\.)?\w+\.(edu|com|org|gov)$", email, re.IGNORECASE):
    print("Valid email address.")
else:
    print("Invalid email address.")

phone_number = input("Enter your phone number: ").strip()

if re.search(r"^[0-9]{10}$", phone_number):
    print("Valid phone number.")
else:
    print("Invalid phone number.")

user_name = input("Enter your username: ").strip()

if re.search(r"^(\w|\s){3,20}$", user_name):
    print("Valid username.")
else:
    print("Invalid username.")