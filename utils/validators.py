from typing import Any


def is_blank(value: Any) -> bool:
    return value is None or value == "" or value == []


def ensure_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]
