from typing import Any

from sqlalchemy.orm import Session

from config.settings import FEEDBACK_STORAGE
from database.db import SessionLocal, init_db
from database.models import Feedback
from database.schemas import ServiceResponse
from engines.feedback_engine import FeedbackEngine
from services.audit_service import AuditService
from utils.helpers import generate_id, write_json


class FeedbackService:
    def __init__(self, session: Session | None = None) -> None:
        init_db()
        self.session = session or SessionLocal()
        self._owns_session = session is None
        self.engine = FeedbackEngine()
        self.audit = AuditService(self.session)

    def close(self) -> None:
        if self._owns_session:
            self.session.close()

    def capture_feedback(self, payload: dict[str, Any], actor: str = "User") -> dict[str, Any]:
        try:
            feedback_payload = self.engine.capture(payload)
        except Exception as exc:
            return ServiceResponse(success=False, errors=[{"error": "invalid_feedback", "message": str(exc)}]).model_dump(mode="json")

        feedback = Feedback(feedback_id=generate_id("FDB"), **feedback_payload.model_dump())
        self.session.add(feedback)
        self.audit.log("capture_feedback", "feedback", feedback.feedback_id, {"tags": feedback.tags}, actor=actor)
        self.session.commit()
        data = {"feedback_id": feedback.feedback_id, **feedback_payload.model_dump()}
        write_json(FEEDBACK_STORAGE / f"{feedback.feedback_id}.json", data)
        return ServiceResponse(success=True, data=data).model_dump(mode="json")
