from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str):
        return False
    cleaned = title.strip()
    if len(cleaned) == 0:
        return False
    if len(cleaned) > 100:
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str):
        return False
    cleaned = description.strip()
    if len(cleaned) == 0:
        return False
    if len(cleaned) > 300:
        return False
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str):
        return False
    cleaned = due_date.strip()
    if len(cleaned) == 0:
        return False
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
        return True
    except ValueError:
        return False