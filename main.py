from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)


def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                add_task(title, description, due_date)
            except ValueError as err:
                print(err)
        elif choice == "2":
            if len(tasks) == 0:
                print("No working currently")
            else:
                for i, task in enumerate(tasks, start=1):
                    status = "Done" if task.get("completed") else "Pending"
                    print(f"{i}. {task['title']} [{status}]")
                raw_index = input("Enter task number to mark complete: ").strip()
                if len(raw_index) > 0 and raw_index.isdigit():
                    try:
                        mark_task_as_complete(int(raw_index) - 1, tasks)
                    except ValueError as err:
                        print(err)
                else:
                    print("Invalid task index.")
        elif choice == "3":
            view_pending_tasks(tasks)
        elif choice == "4":
            progress = calculate_progress(tasks)
            print(f"Progress: {progress:.1f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()