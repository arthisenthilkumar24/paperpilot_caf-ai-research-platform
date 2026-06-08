from typing import Any

from sqlalchemy.orm import Session

from config.settings import CONTEXT_STORAGE
from database.db import SessionLocal, init_db
from database.models import Context
from database.schemas import ServiceResponse
from engines.context_builder import ContextBuilder
from engines.question_engine import QuestionEngine
from engines.validation_engine import ValidationEngine
from services.audit_service import AuditService
from utils.helpers import write_json


class ContextService:
    def __init__(self, session: Session | None = None) -> None:
        init_db()
        self.session = session or SessionLocal()
        self._owns_session = session is None
        self.questions = QuestionEngine()
        self.validator = ValidationEngine()
        self.builder = ContextBuilder()
        self.audit = AuditService(self.session)

    def close(self) -> None:
        if self._owns_session:
            self.session.close()

    def validate_answers(self, answers: dict[str, Any]) -> dict[str, Any]:
        questions = self.questions.visible_questions(answers)
        valid, errors = self.validator.validate_answers(questions, answers)
        return ServiceResponse(success=valid, data={"question_count": len(questions)}, errors=errors).model_dump(mode="json")

    def create_context(self, answers: dict[str, Any], actor: str = "User") -> dict[str, Any]:
        validation = self.validate_answers(answers)
        if not validation["success"]:
            return validation

        context_payload = self.builder.build(answers)
        record = Context(context_id=context_payload.context_id, payload=context_payload.model_dump())
        self.session.add(record)
        self.audit.log("create_context", "context", record.context_id, {"source": "validated_answers"}, actor=actor)
        self.session.commit()
        write_json(CONTEXT_STORAGE / f"{record.context_id}.json", context_payload.model_dump())
        return ServiceResponse(success=True, data={"context": context_payload.model_dump()}).model_dump(mode="json")
