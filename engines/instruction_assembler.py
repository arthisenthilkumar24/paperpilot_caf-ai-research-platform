import re
from typing import Any

from config.settings import TEMPLATES_PATH
from database.schemas import ContextPayload
from utils.helpers import load_json


class InstructionAssembler:
    placeholder_pattern = re.compile(r"{{\s*([a-zA-Z0-9_]+)\s*}}")

    def __init__(self, templates_path=TEMPLATES_PATH) -> None:
        self.templates_path = templates_path

    def load_templates(self) -> list[dict[str, Any]]:
        return load_json(self.templates_path)

    def get_template(self, template_id: str) -> dict[str, Any]:
        for template in self.load_templates():
            if template["template_id"] == template_id:
                return template
        raise ValueError(f"Template not found: {template_id}")

    def assemble(self, context: ContextPayload | dict[str, Any], template_id: str | None = None) -> str:
        if isinstance(context, dict):
            context = ContextPayload(**context)
        template = self.get_template(template_id or context.template_id)
        values = context.model_dump()

        def replace(match: re.Match[str]) -> str:
            key = match.group(1)
            value = values.get(key, "")
            if isinstance(value, list):
                return "\n".join(f"- {item}" for item in value)
            return str(value)

        return self.placeholder_pattern.sub(replace, template["content"])

    def assemble_by_structure(self, context: ContextPayload | dict[str, Any], structure: list[str]) -> str:
        if isinstance(context, dict):
            context = ContextPayload(**context)
        values = context.model_dump()
        blocks: list[str] = []
        for key in structure:
            value = values.get(key, "")
            if isinstance(value, list):
                rendered = "\n".join(f"- {item}" for item in value)
            else:
                rendered = str(value)
            blocks.append(f"{key.replace('_', ' ').title()}:\n{rendered}")
        return "\n\n".join(blocks)
