from typing import Any

from config.settings import PROMPT_TEMPLATE_STORAGE
from utils.helpers import generate_id, load_json, write_json
from utils.timestamps import utc_now_iso


class PromptTemplateStore:
    def __init__(self) -> None:
        self.storage_dir = PROMPT_TEMPLATE_STORAGE

    def list_templates(self) -> list[dict[str, Any]]:
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        templates: list[dict[str, Any]] = []
        for path in sorted(self.storage_dir.glob("*.json")):
            templates.append(load_json(path))
        return templates

    def save_template(self, name: str, category: str, prompt: str) -> dict[str, Any]:
        template_id = generate_id("PTPL")
        payload = {
            "template_id": template_id,
            "name": name.strip() or "Untitled Prompt Template",
            "category": category.strip() or "General",
            "prompt": prompt,
            "created_at": utc_now_iso(),
            "updated_at": utc_now_iso(),
            "governance": "CAF-governed reusable prompt template",
        }
        write_json(self.storage_dir / f"{template_id}.json", payload)
        return payload

    def update_template(self, template_id: str, name: str, category: str, prompt: str) -> dict[str, Any]:
        path = self.storage_dir / f"{template_id}.json"
        if not path.exists():
            raise FileNotFoundError(f"Prompt template not found: {template_id}")
        payload = load_json(path)
        payload.update(
            {
                "name": name.strip() or payload["name"],
                "category": category.strip() or payload["category"],
                "prompt": prompt,
                "updated_at": utc_now_iso(),
            }
        )
        write_json(path, payload)
        return payload

    def get_template(self, template_id: str) -> dict[str, Any] | None:
        path = self.storage_dir / f"{template_id}.json"
        return load_json(path) if path.exists() else None
