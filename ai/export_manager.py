from typing import Literal

from utils.timestamps import utc_now_iso


ExportKind = Literal["prompt", "output", "full_draft"]


class ExportManager:
    def as_text(self, title: str, prompt: str, output: str = "", kind: ExportKind = "full_draft") -> str:
        parts = [
            title,
            f"Export kind: {kind}",
            f"Generated at: {utc_now_iso()}",
            "",
            "PROMPT",
            prompt,
        ]
        if output:
            parts.extend(["", "AI OUTPUT", output])
        return "\n".join(parts)

    def as_markdown(self, title: str, prompt: str, output: str = "", kind: ExportKind = "full_draft") -> str:
        markdown = [
            f"# {title}",
            "",
            f"- Export kind: `{kind}`",
            f"- Generated at: `{utc_now_iso()}`",
            "- Governance: CAF-controlled, human-reviewed, auditable",
            "",
            "## Prompt",
            "",
            "```text",
            prompt,
            "```",
        ]
        if output:
            markdown.extend(["", "## AI Output", "", output])
        return "\n".join(markdown)
