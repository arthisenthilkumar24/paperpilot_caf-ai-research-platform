from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from config.settings import VARIANT_STORAGE
from database.db import SessionLocal, init_db
from database.models import Context, Instruction, IterationLink, Variant
from database.schemas import ServiceResponse, VariantCreate
from engines.iteration_controller import IterationController
from engines.variant_manager import VariantManager
from services.audit_service import AuditService
from utils.helpers import generate_id, write_json


class VariantService:
    def __init__(self, session: Session | None = None) -> None:
        init_db()
        self.session = session or SessionLocal()
        self._owns_session = session is None
        self.manager = VariantManager()
        self.iterations = IterationController()
        self.audit = AuditService(self.session)

    def close(self) -> None:
        if self._owns_session:
            self.session.close()

    def create_variant(
        self,
        context_id: str,
        instruction_id: str,
        name: str,
        structure: list[str],
        parent_variant_id: str | None = None,
        actor: str = "User",
    ) -> dict[str, Any]:
        context = self.session.get(Context, context_id)
        instruction = self.session.get(Instruction, instruction_id)
        if context is None or instruction is None:
            return ServiceResponse(success=False, errors=[{"error": "not_found", "message": "Context or instruction not found."}]).model_dump(mode="json")

        request = VariantCreate(
            context_id=context_id,
            instruction_id=instruction_id,
            name=name,
            structure=structure,
            parent_variant_id=parent_variant_id,
        )
        content = self.manager.create_variant_content(context.payload, request.structure)
        variant = Variant(variant_id=generate_id("VAR"), content=content, **request.model_dump())
        self.session.add(variant)
        link = self.iterations.link(parent_variant_id or instruction_id, variant.variant_id, "create_variant", actor)
        self.session.add(IterationLink(**{key: value for key, value in link.items() if key != "created_at"}))
        self.audit.log("create_variant", "variant", variant.variant_id, {"parent_variant_id": parent_variant_id}, actor=actor)
        self.session.commit()
        write_json(VARIANT_STORAGE / f"{variant.variant_id}.json", {"content": content, **request.model_dump()})
        return ServiceResponse(success=True, data={"variant_id": variant.variant_id, "content": content}).model_dump(mode="json")

    def list_lineage(self, context_id: str) -> dict[str, Any]:
        variants = self.session.scalars(select(Variant).where(Variant.context_id == context_id).order_by(Variant.created_at)).all()
        data = [
            {
                "variant_id": variant.variant_id,
                "parent_variant_id": variant.parent_variant_id,
                "name": variant.name,
                "structure": variant.structure,
                "created_at": variant.created_at.isoformat(),
            }
            for variant in variants
        ]
        return ServiceResponse(success=True, data=data).model_dump(mode="json")
