from datetime import datetime

from task_manager.validation import is_valid_date, is_valid_index, is_valid_text

tasks = []


def add_task(title, description, due_date):
    if not is_valid_text(title, min_length=1):
        print("Invalid title.")
        return None
    if not is_valid_text(description, min_length=1):
        print("Invalid description.")
        return None
    if not is_valid_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD.")
        return None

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
    if not is_valid_index(index, tasks):
        print("Invalid task number.")
        return False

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
        progress = 0.0
        print(f"Progress: {progress:.1f}% (0/0 completed)")
        return progress

    completed_count = sum(1 for task in tasks if task.get("completed"))
    progress = (completed_count / len(tasks)) * 100
    print(f"Progress: {progress:.1f}% ({completed_count}/{len(tasks)} completed)")
    return progress