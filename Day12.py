users = [
    {"id": 1, "name": "John Doe", "age": 30, "job": "Software Engineer","Skills": "Python"},
    {"id": 2, "name": "John Dax", "age": 31, "job": "Software Engineer","Skills": "Java"},
    {"id": 3, "name": "John Doc", "age": 32, "job": "Software Engineer","Skills": "C++"}

]

for user in users:
   print(user["id"], end=". ")
   print( user["name"], user["age"], sep=": ", end=" ( ")
   print( user["job"], user["Skills"], sep=": ", end=" )\n")