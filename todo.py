tasks = []

while True:
    print("\n1.Add Task  2.View Tasks  3.Delete Task  4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        for i, task in enumerate(tasks, start=1):
            print(i, task)

    elif choice == "3":
        num = int(input("Enter task number: "))
        tasks.pop(num - 1)
        print("Task deleted!")

    elif choice == "4":
        break

    else:
        print("Invalid choice")
