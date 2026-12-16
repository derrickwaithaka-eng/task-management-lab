from datetime import datetime


def is_valid_text(value, min_length=1, max_length=200):
    if not isinstance(value, str):
        return False
    cleaned = value.strip()
    if len(cleaned) < min_length or len(cleaned) > max_length:
        return False
    return True


def is_valid_date(date_str):
    if not isinstance(date_str, str):
        return False
    cleaned = date_str.strip()
    if len(cleaned) == 0:
        return False
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def is_valid_index(index, items):
    if not isinstance(items, list) or len(items) == 0:
        return False
    if isinstance(index, bool) or not isinstance(index, int):
        return False
    return 0 <= index < len(items)