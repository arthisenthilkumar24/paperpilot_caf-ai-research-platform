from engines.context_builder import ContextBuilder
from engines.question_engine import QuestionEngine
from engines.validation_engine import ValidationEngine


def test_context_builder_uses_only_user_values() -> None:
    answers = {
        "task_objective": "Build a deterministic instruction package.",
        "target_audience": "Internal reviewers",
        "tone_style": "Technical and audit-oriented",
        "constraints": ["No automatic variant ranking"],
        "output_structure": "Objective, Constraints, Output",
        "risk_level": "Medium",
    }

    context = ContextBuilder().build(answers)

    assert context.task_objective == answers["task_objective"]
    assert context.constraints == answers["constraints"]
    assert context.review_escalation == ""
    assert context.context_id.startswith("CTX-")


def test_validation_rejects_missing_required_fields() -> None:
    questions = QuestionEngine().visible_questions({})
    valid, errors = ValidationEngine().validate_answers(questions, {})

    assert valid is False
    assert any(error["question_id"] == "task_objective" for error in errors)
