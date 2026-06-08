from typing import Any

from database.schemas import FeedbackCreate, QuestionSchema
from utils.validators import is_blank


class ValidationEngine:
    def validate_answers(
        self,
        questions: list[QuestionSchema],
        answers: dict[str, Any],
    ) -> tuple[bool, list[dict[str, Any]]]:
        errors: list[dict[str, Any]] = []
        visible_ids = {question.question_id for question in questions}

        for question in questions:
            value = answers.get(question.question_id)
            if question.required and is_blank(value):
                errors.append(
                    {
                        "question_id": question.question_id,
                        "error": "required",
                        "message": "This field is required.",
                    }
                )
                continue

            if is_blank(value):
                continue

            if question.type in {"text", "textarea"} and not isinstance(value, str):
                errors.append({"question_id": question.question_id, "error": "type", "message": "Expected text."})
            if question.type == "select":
                if not isinstance(value, str):
                    errors.append({"question_id": question.question_id, "error": "type", "message": "Expected single selection."})
                elif question.options and value not in question.options:
                    errors.append({"question_id": question.question_id, "error": "allowed_value", "message": "Value is not allowed."})
            if question.type in {"multi-select", "multiselect"}:
                if not isinstance(value, list):
                    errors.append({"question_id": question.question_id, "error": "type", "message": "Expected list of selections."})
                elif question.options:
                    invalid = [item for item in value if item not in question.options]
                    if invalid:
                        errors.append(
                            {
                                "question_id": question.question_id,
                                "error": "allowed_value",
                                "message": "One or more values are not allowed.",
                                "values": invalid,
                            }
                        )

        unknown = sorted(set(answers) - visible_ids)
        for question_id in unknown:
            errors.append(
                {
                    "question_id": question_id,
                    "error": "unknown_or_hidden",
                    "message": "Answer does not map to a visible configured question.",
                }
            )

        return not errors, errors

    def validate_feedback(self, payload: dict[str, Any]) -> tuple[bool, list[dict[str, Any]]]:
        try:
            FeedbackCreate(**payload)
            return True, []
        except Exception as exc:
            return False, [{"error": "invalid_feedback", "message": str(exc)}]
