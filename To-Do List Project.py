# To-Do List Application
# Using list, if-else and for loop

tasks = []   # list to store tasks

while True:
    print("===== TO DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Task")
    print("3. Mark Task Done")
    print("4. Delete Task")
    print("5. Exit")

    user_number = int(input("Enter Number: "))
    print("\n")

    # 1. Add Task
    if user_number == 1:
        n = int(input("How many tasks you want to add: "))
        for i in range(n):
            task = input("Enter task: ")
            tasks.append(task)
        print("Tasks added successfully!\n")

    # 2. View Task
    elif user_number == 2:
        if len(tasks) == 0:
            print("No tasks available.\n")
        else:
            print("Your Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(i, task)
            print()

    # 3. Mark Task Done
    elif user_number == 3:
        mark_task_done = input("Enter task name to mark done: ")

        if mark_task_done in tasks:
            print(mark_task_done, "task is marked as done!\n")
        else:
            print("Wrong task name.\n")

    # 4. Delete Task
    elif user_number == 4:
        delete_task = input("Enter task name to delete: ")

        if delete_task in tasks:
            tasks.remove(delete_task)
            print("Task removed successfully!\n")
        else:
            print("Task not found.\n")

    # 5. Exit
    elif user_number == 5:
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter 1 to 5.\n")
