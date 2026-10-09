import json

profile = {
    "name": "John Doe",
    "skills": ["Python", "UI/UX"]
}

with open("profile.json", "r") as file:
    profile = json.load(file)

print(profile["name"])
print(profile["skills"])