import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://jsonplaceholder.typicode.com/" + sys.argv[1])

users = response.json()
for user in users:
    print(user["address"])