tasks = []

with open("tasks.txt", "r") as file:
    for line in file:
        tasks.append(line.rstrip())

for task in sorted(tasks, reverse=True):
        print(f"Hello, {task}")