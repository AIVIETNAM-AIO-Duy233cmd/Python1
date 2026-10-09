users = [
    {"id": 1, "name": "John Doe", "age": 36},
    {"id": 2, "name": "John Dax", "age": 31},
    {"id": 3, "name": "John Doc", "age": 32},
    {"id": 4, "name": "John Dog", "age": 33},
    {"id": 5, "name": "John Dox", "age": 35}

]

print("List of users:")
for user in users:
   print(user["id"], end=". ")
   print( user["name"], user["age"], sep="- ", end="\n")

i = users[0]

for user in users:
    if user["age"] > i["age"]:
        i = user

print("The oldest user is:")
print(i["id"], end=". ")
print(i["name"], i["age"], sep="- ")