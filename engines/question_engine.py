from collections import defaultdict
from typing import Any

from config.settings import QUESTIONS_PATH
from database.schemas import QuestionSchema
from utils.helpers import load_json


class QuestionEngine:
    def __init__(self, questions_path=QUESTIONS_PATH) -> None:
        self.questions_path = questions_path

    def load_questions(self) -> list[QuestionSchema]:
        return [QuestionSchema(**item) for item in load_json(self.questions_path)]

    def visible_questions(self, answers: dict[str, Any] | None = None) -> list[QuestionSchema]:
        answers = answers or {}
        visible: list[QuestionSchema] = []
        for question in self.load_questions():
            condition = question.visible_when
            if not condition:
                visible.append(question)
                continue
            source_id = condition.get("question_id")
            allowed = condition.get("values", [])
            if answers.get(source_id) in allowed:
                visible.append(question)
        return visible

    def categorized_questions(self, answers: dict[str, Any] | None = None) -> dict[str, list[dict[str, Any]]]:
        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for question in self.visible_questions(answers):
            grouped[question.category].append(question.model_dump())
        return dict(grouped)
