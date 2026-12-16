from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        raise ValueError("Task title must be a string.")
    if len(title) == 0 or len(title.strip()) == 0:
        raise ValueError("Task title cannot be empty.")
    if len(title) > 100 or len(title.strip()) > 100:
        raise ValueError("Task title is too long.")
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        raise ValueError("Task description must be a string.")
    if len(description) == 0 or len(description.strip()) == 0:
        raise ValueError("Task description cannot be empty.")
    if len(description) > 300 or len(description.strip()) > 300:
        raise ValueError("Task description is too long.")
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        raise ValueError("Due date must be a string.")
    if len(due_date) == 0 or len(due_date.strip()) == 0:
        raise ValueError("Due date cannot be empty.")
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True
    except ValueError as exc:
        raise ValueError("Due date must be in YYYY-MM-DD format.") from exc
