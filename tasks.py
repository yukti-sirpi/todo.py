tasks = []

while True:
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == "2":
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            print(i + 1, "\n-", tasks[i])

    elif choice == "3":
        print("\nYour Tasks:")
        for i in range(len(tasks)):
            print(i + 1, "-", tasks[i])

        num = int(input("Enter task number to delete: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted")
        else:
            print("Invalid number")

    elif choice == "4":
        break

    else:
        print("Invalid choice")