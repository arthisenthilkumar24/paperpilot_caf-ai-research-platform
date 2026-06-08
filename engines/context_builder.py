from typing import Any

from database.schemas import ContextPayload
from utils.helpers import generate_id
from utils.timestamps import utc_now_iso
from utils.validators import ensure_list


class ContextBuilder:
    FIELD_MAP = {
        "task_objective": "task_objective",
        "target_audience": "target_audience",
        "tone_style": "tone_style",
        "constraints": "constraints",
        "output_structure": "output_structure",
        "risk_level": "risk_level",
        "review_escalation": "review_escalation",
        "template_id": "template_id",
    }

    def build(self, answers: dict[str, Any], context_id: str | None = None) -> ContextPayload:
        payload: dict[str, Any] = {"context_id": context_id or generate_id("CTX")}
        for answer_key, context_key in self.FIELD_MAP.items():
            value = answers.get(answer_key)
            if context_key == "constraints":
                value = ensure_list(value)
            payload[context_key] = value if value is not None else ([] if context_key == "constraints" else "")
        payload["template_id"] = payload.get("template_id") or "TPL-RESEARCH-V3"
        return ContextPayload(**payload)

    def to_record(self, context: ContextPayload) -> dict[str, Any]:
        record = context.model_dump()
        record["created_at"] = utc_now_iso()
        return record
