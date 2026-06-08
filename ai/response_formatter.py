from typing import Any

from utils.timestamps import utc_now_iso


def format_generation_response(
    prompt_used: str,
    generated_output: str,
    model: str,
    task_type: str,
    version_id: str | None = None,
    instruction_id: str | None = None,
) -> dict[str, Any]:
    return {
        "prompt_used": prompt_used,
        "generated_output": generated_output,
        "timestamp": utc_now_iso(),
        "version_metadata": {
            "model": model,
            "task_type": task_type,
            "temperature": 0.3,
            "instruction_id": instruction_id,
            "version_id": version_id,
            "governance": "CAF-controlled, human-reviewed, auditable",
        },
    }
