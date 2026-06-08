from typing import Any

from database.schemas import FeedbackCreate


class FeedbackEngine:
    def capture(self, payload: dict[str, Any]) -> FeedbackCreate:
        return FeedbackCreate(**payload)
