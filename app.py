
tasks = []


# Add a new tasks
def add_task(task):
    if not task.strip():
        raise ValueError("Task cannot be empty")

    task_id = max((t["id"] for t in tasks), default=0) + 1

    tasks.append({
        "id": task_id,
        "task": task,
        "completed": False
    })

    return "Task added successfully!"


# Display all tasks
def list_tasks():
    return tasks


# Mark a task as completed
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return "Task completed successfully!"

    raise ValueError("Task not found!")


# Delete a task
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return "Task deleted successfully!"

    raise ValueError("Task not found!")


# Display task statistics
def task_stats():
    total = len(tasks)
    completed = sum(task["completed"] for task in tasks)
    pending = total - completed

    return {
        "total": total,
        "completed": completed,
        "pending": pending
    }


# Interactive command-line menu
def main():

    print("\n================================")
    print("       WELCOME TO TASK MANAGER")
    print("================================")

    while True:

        print("\nWhat would you like to do?")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Complete a task")
        print("4. Delete a task")
        print("5. View task statistics")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                task = input("Enter task description: ")
                print(add_task(task))

            elif choice == "2":
                all_tasks = list_tasks()

                if not all_tasks:
                    print("No tasks available.")
                else:
                    print("\nYour Tasks:")
                    for task in all_tasks:
                        status = "Completed" if task["completed"] else "Pending"
                        print(
                            f'{task["id"]}. {task["task"]} - {status}'
                        )

            elif choice == "3":
                task_id = int(input("Enter task ID: "))
                print(complete_task(task_id))

            elif choice == "4":
                task_id = int(input("Enter task ID: "))
                print(delete_task(task_id))

            elif choice == "5":
                stats = task_stats()

                print("\nTask Statistics")
                print("Total:", stats["total"])
                print("Completed:", stats["completed"])
                print("Pending:", stats["pending"])

            elif choice == "6":
                print("\nThank you for using Task Manager!")
                break

            else:
                print("Invalid choice! Please select 1-6.")

        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
