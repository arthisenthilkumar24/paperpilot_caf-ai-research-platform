from typing import Any

from utils.helpers import generate_id
from utils.timestamps import utc_now_iso


class IterationController:
    def link(self, parent_artifact_id: str, child_artifact_id: str, action: str, actor: str) -> dict[str, Any]:
        return {
            "iteration_id": generate_id("ITR"),
            "parent_artifact_id": parent_artifact_id,
            "child_artifact_id": child_artifact_id,
            "action": action,
            "actor": actor,
            "created_at": utc_now_iso(),
        }
