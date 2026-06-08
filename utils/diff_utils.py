import difflib
from typing import Any


def unified_diff(previous: str, current: str) -> list[str]:
    return list(
        difflib.unified_diff(
            previous.splitlines(),
            current.splitlines(),
            fromfile="previous",
            tofile="current",
            lineterm="",
        )
    )


def field_diff(previous: dict[str, Any], current: dict[str, Any]) -> list[dict[str, Any]]:
    keys = sorted(set(previous) | set(current))
    return [
        {"field": key, "previous": previous.get(key), "current": current.get(key)}
        for key in keys
        if previous.get(key) != current.get(key)
    ]
