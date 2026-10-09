tasks = [None]

while True:
    lists = ["1.Add task", "2.View tasks", "3.Delete task", "4.Exit"]
    for list in lists:
        print(list)
    c = input("Enter your choice: ")

    if c == "1":
        task = input("Enter task: ")
        tasks.append(task)
        if None in tasks:
            tasks.remove(None)
        print("Task added successfully!")

        file = open("tasks.txt", "a")
        file.write(f"{task}\n")
        file.close()
    elif c == "2":
        print(tasks)
    elif c == "3":
        task_delete = input("Enter task to delete: ")
        if task_delete in tasks:
            tasks.remove(task_delete)
            print("Task deleted successfully!")
            if len(tasks) == 0:
                tasks.append(None)
        else:
            print("Task not found.")
       
    elif c == "4":
        print("Exit")
        break   

