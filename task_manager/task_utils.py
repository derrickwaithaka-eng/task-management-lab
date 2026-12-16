from datetime import datetime

from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

tasks = []


def add_task(title, description, due_date):
    if not validate_task_title(title):
        raise ValueError("Invalid task title.")
    if not validate_task_description(description):
        raise ValueError("Invalid task description.")
    if not validate_due_date(due_date):
        raise ValueError("Invalid due date.")

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    tasks.append(task)
    print("Task added successfully!")
    return task


def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(tasks, list) or len(tasks) == 0:
        print("No working currently")
        return False
    if isinstance(index, bool) or not isinstance(index, int):
        raise ValueError("Invalid task index.")
    if index < 0 or index >= len(tasks):
        raise ValueError("Task index out of range.")

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(tasks=tasks):
    if not isinstance(tasks, list) or len(tasks) == 0:
        print("No working currently")
        return []

    pending = [task for task in tasks if not task.get("completed")]
    if len(pending) == 0:
        print("No working currently")
        return []

    for i, task in enumerate(pending, start=1):
        print(f"{i}. {task['title']} (Due: {task['due_date']}) - {task['description']}")
    return pending


def calculate_progress(tasks=tasks):
    if not isinstance(tasks, list) or len(tasks) == 0:
        return 0.0

    completed_count = sum(1 for task in tasks if task.get("completed"))
    progress = (completed_count / len(tasks)) * 100
    return progress