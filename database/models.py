from datetime import datetime
from typing import Any

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.sqlite import JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from utils.timestamps import utc_now


class Question(Base):
    __tablename__ = "questions"

    question_id: Mapped[str] = mapped_column(String(80), primary_key=True)
    label: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[str] = mapped_column(String(40), nullable=False)
    required: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    category: Mapped[str] = mapped_column(String(80), nullable=False)
    options: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)
    visible_when: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)


class Context(Base):
    __tablename__ = "contexts"

    context_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    payload: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)

    instructions: Mapped[list["Instruction"]] = relationship(back_populates="context")
    variants: Mapped[list["Variant"]] = relationship(back_populates="context")
    feedback: Mapped[list["Feedback"]] = relationship(back_populates="context")


class Instruction(Base):
    __tablename__ = "instructions"

    instruction_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    context_id: Mapped[str] = mapped_column(ForeignKey("contexts.context_id"), nullable=False)
    template_id: Mapped[str] = mapped_column(String(80), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    manual_edit: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    context: Mapped[Context] = relationship(back_populates="instructions")
    versions: Mapped[list["Version"]] = relationship(back_populates="instruction")
    variants: Mapped[list["Variant"]] = relationship(back_populates="instruction")
    feedback: Mapped[list["Feedback"]] = relationship(back_populates="instruction")


class Version(Base):
    __tablename__ = "versions"

    version_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    instruction_id: Mapped[str] = mapped_column(ForeignKey("instructions.instruction_id"), nullable=False)
    parent_version_id: Mapped[str | None] = mapped_column(ForeignKey("versions.version_id"), nullable=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    change_description: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    immutable: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    instruction: Mapped[Instruction] = relationship(back_populates="versions", foreign_keys=[instruction_id])
    parent: Mapped["Version | None"] = relationship(remote_side=[version_id], foreign_keys=[parent_version_id])


class Variant(Base):
    __tablename__ = "variants"

    variant_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    context_id: Mapped[str] = mapped_column(ForeignKey("contexts.context_id"), nullable=False)
    instruction_id: Mapped[str] = mapped_column(ForeignKey("instructions.instruction_id"), nullable=False)
    parent_variant_id: Mapped[str | None] = mapped_column(ForeignKey("variants.variant_id"), nullable=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    structure: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    context: Mapped[Context] = relationship(back_populates="variants")
    instruction: Mapped[Instruction] = relationship(back_populates="variants")
    parent: Mapped["Variant | None"] = relationship(remote_side=[variant_id], foreign_keys=[parent_variant_id])
    feedback: Mapped[list["Feedback"]] = relationship(back_populates="variant")


class Feedback(Base):
    __tablename__ = "feedback"

    feedback_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    context_id: Mapped[str | None] = mapped_column(ForeignKey("contexts.context_id"), nullable=True)
    instruction_id: Mapped[str | None] = mapped_column(ForeignKey("instructions.instruction_id"), nullable=True)
    variant_id: Mapped[str | None] = mapped_column(ForeignKey("variants.variant_id"), nullable=True)
    rating: Mapped[int] = mapped_column(Integer, nullable=False)
    tags: Mapped[list[str]] = mapped_column(JSON, nullable=False, default=list)
    manual_edit_flag: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    regeneration_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    completion_time_seconds: Mapped[int | None] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    context: Mapped[Context | None] = relationship(back_populates="feedback")
    instruction: Mapped[Instruction | None] = relationship(back_populates="feedback")
    variant: Mapped[Variant | None] = relationship(back_populates="feedback")


class IterationLink(Base):
    __tablename__ = "iteration_links"

    iteration_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    parent_artifact_id: Mapped[str] = mapped_column(String(80), nullable=False)
    child_artifact_id: Mapped[str] = mapped_column(String(80), nullable=False)
    action: Mapped[str] = mapped_column(String(80), nullable=False)
    actor: Mapped[str] = mapped_column(String(120), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    audit_id: Mapped[str] = mapped_column(String(40), primary_key=True)
    actor: Mapped[str] = mapped_column(String(120), nullable=False)
    action: Mapped[str] = mapped_column(String(120), nullable=False)
    artifact_type: Mapped[str] = mapped_column(String(80), nullable=False)
    artifact_id: Mapped[str] = mapped_column(String(80), nullable=False)
    details: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
