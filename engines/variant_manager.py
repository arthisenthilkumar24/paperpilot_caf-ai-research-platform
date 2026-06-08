from database.schemas import ContextPayload
from engines.instruction_assembler import InstructionAssembler


class VariantManager:
    def __init__(self) -> None:
        self.assembler = InstructionAssembler()

    def create_variant_content(self, context: ContextPayload | dict, structure: list[str]) -> str:
        return self.assembler.assemble_by_structure(context, structure)

    def lineage(self, variants: list[dict]) -> list[dict]:
        return [
            {
                "variant_id": variant["variant_id"],
                "parent_variant_id": variant.get("parent_variant_id"),
                "name": variant["name"],
            }
            for variant in variants
        ]
