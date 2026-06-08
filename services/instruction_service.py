from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from config.settings import INSTRUCTION_STORAGE
from database.db import SessionLocal, init_db
from database.models import Context, Instruction, IterationLink, Version
from database.schemas import InstructionCreate, ServiceResponse, VersionCreate
from engines.instruction_assembler import InstructionAssembler
from engines.iteration_controller import IterationController
from engines.version_controller import VersionController
from services.audit_service import AuditService
from utils.helpers import generate_id, write_json


class InstructionService:
    def __init__(self, session: Session | None = None) -> None:
        init_db()
        self.session = session or SessionLocal()
        self._owns_session = session is None
        self.assembler = InstructionAssembler()
        self.version_controller = VersionController()
        self.iterations = IterationController()
        self.audit = AuditService(self.session)

    def close(self) -> None:
        if self._owns_session:
            self.session.close()

    def assemble_instruction(
        self,
        context_id: str,
        template_id: str | None = None,
        manual_content: str | None = None,
        manual_edit: bool = False,
        actor: str = "User",
    ) -> dict[str, Any]:
        context = self.session.get(Context, context_id)
        if context is None:
            return ServiceResponse(success=False, errors=[{"error": "not_found", "message": "Context not found."}]).model_dump(mode="json")

        request = InstructionCreate(
            context_id=context_id,
            template_id=template_id or context.payload.get("template_id", "TPL-RESEARCH-V3"),
            manual_content=manual_content,
            manual_edit=manual_edit,
        )
        content = request.manual_content if request.manual_content is not None else self.assembler.assemble(context.payload, request.template_id)
        instruction = Instruction(
            instruction_id=generate_id("INS"),
            context_id=context_id,
            template_id=request.template_id,
            content=content,
            manual_edit=request.manual_edit,
        )
        self.session.add(instruction)
        link = self.iterations.link(context_id, instruction.instruction_id, "assemble_instruction", actor)
        self.session.add(IterationLink(**{key: value for key, value in link.items() if key != "created_at"}))
        self.audit.log("assemble_instruction", "instruction", instruction.instruction_id, {"context_id": context_id}, actor=actor)
        self.session.commit()
        write_json(INSTRUCTION_STORAGE / f"{instruction.instruction_id}.json", {"content": content, "context_id": context_id})
        return ServiceResponse(
            success=True,
            data={"instruction_id": instruction.instruction_id, "content": content, "manual_edit": instruction.manual_edit},
        ).model_dump(mode="json")

    def create_version(
        self,
        instruction_id: str,
        content: str,
        change_description: str,
        parent_version_id: str | None = None,
        actor: str = "User",
    ) -> dict[str, Any]:
        instruction = self.session.get(Instruction, instruction_id)
        if instruction is None:
            return ServiceResponse(success=False, errors=[{"error": "not_found", "message": "Instruction not found."}]).model_dump(mode="json")

        request = VersionCreate(
            instruction_id=instruction_id,
            content=content,
            change_description=change_description,
            parent_version_id=parent_version_id,
        )
        version = Version(version_id=generate_id("VER"), **request.model_dump())
        self.session.add(version)
        link = self.iterations.link(instruction_id, version.version_id, "create_version", actor)
        self.session.add(IterationLink(**{key: value for key, value in link.items() if key != "created_at"}))
        self.audit.log("create_version", "version", version.version_id, {"instruction_id": instruction_id}, actor=actor)
        self.session.commit()
        return ServiceResponse(
            success=True,
            data={
                "version_id": version.version_id,
                "instruction_id": instruction_id,
                "immutable": version.immutable,
                "created_at": version.created_at.isoformat(),
            },
        ).model_dump(mode="json")

    def rollback_version(self, version_id: str, actor: str = "User") -> dict[str, Any]:
        selected = self.session.get(Version, version_id)
        if selected is None:
            return ServiceResponse(success=False, errors=[{"error": "not_found", "message": "Version not found."}]).model_dump(mode="json")
        content = self.version_controller.rollback_content(selected.content)
        return self.create_version(
            selected.instruction_id,
            content,
            f"Rollback to immutable version {version_id}",
            parent_version_id=version_id,
            actor=actor,
        )

    def version_history(self, instruction_id: str) -> dict[str, Any]:
        versions = self.session.scalars(
            select(Version).where(Version.instruction_id == instruction_id).order_by(Version.created_at.desc())
        ).all()
        return ServiceResponse(
            success=True,
            data=[
                {
                    "version_id": item.version_id,
                    "parent_version_id": item.parent_version_id,
                    "change_description": item.change_description,
                    "created_at": item.created_at.isoformat(),
                    "immutable": item.immutable,
                }
                for item in versions
            ],
        ).model_dump(mode="json")
