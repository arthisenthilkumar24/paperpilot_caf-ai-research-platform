from typing import Any

from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from config.settings import SYSTEM_ACTOR
from database.models import AuditLog, IterationLink
from utils.helpers import generate_id


class AuditService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def log(
        self,
        action: str,
        artifact_type: str,
        artifact_id: str,
        details: dict[str, Any] | None = None,
        actor: str = SYSTEM_ACTOR,
    ) -> AuditLog:
        entry = AuditLog(
            audit_id=generate_id("AUD"),
            actor=actor,
            action=action,
            artifact_type=artifact_type,
            artifact_id=artifact_id,
            details=details or {},
        )
        self.session.add(entry)
        return entry

    def list_logs(self, limit: int = 100) -> list[dict[str, Any]]:
        logs = self.session.scalars(select(AuditLog).order_by(AuditLog.created_at.desc()).limit(limit)).all()
        return [
            {
                "audit_id": log.audit_id,
                "actor": log.actor,
                "action": log.action,
                "artifact_type": log.artifact_type,
                "artifact_id": log.artifact_id,
                "details": log.details,
                "created_at": log.created_at.isoformat(),
            }
            for log in logs
        ]

    def get_iteration_history(self, artifact_id: str) -> list[dict[str, Any]]:
        links = self.session.scalars(
            select(IterationLink)
            .where(or_(IterationLink.parent_artifact_id == artifact_id, IterationLink.child_artifact_id == artifact_id))
            .order_by(IterationLink.created_at)
        ).all()
        return [
            {
                "iteration_id": link.iteration_id,
                "parent_artifact_id": link.parent_artifact_id,
                "child_artifact_id": link.child_artifact_id,
                "action": link.action,
                "actor": link.actor,
                "created_at": link.created_at.isoformat(),
            }
            for link in links
        ]
