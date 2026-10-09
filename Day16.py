tasks = []

while True:
    print("1. Add task")
    print("2. View tasks")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        task = input("Task: ")
        tasks.append(task)

    elif choice == "2":
        for i in range(len(tasks)):
            print(i + 1, tasks[i])

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")