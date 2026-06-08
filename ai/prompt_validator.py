from dataclasses import dataclass


@dataclass(frozen=True)
class PromptValidationResult:
    valid: bool
    errors: list[str]
    warnings: list[str]
    character_count: int

    def as_dict(self) -> dict:
        return {
            "valid": self.valid,
            "errors": self.errors,
            "warnings": self.warnings,
            "character_count": self.character_count,
        }


class PromptValidator:
    def validate(self, prompt: str) -> dict:
        errors: list[str] = []
        warnings: list[str] = []
        stripped = prompt.strip()

        if not stripped:
            errors.append("Prompt cannot be empty.")
        if len(stripped) < 80:
            warnings.append("Prompt is very short for structured academic generation.")
        if "CAF Governance Rules:" not in stripped:
            warnings.append("CAF governance rules are not visible in the prompt.")
        if "Do not invent citations" not in stripped:
            warnings.append("Citation hallucination guardrail is missing.")
        if len(stripped) > 24000:
            warnings.append("Prompt is long and may approach model context limits.")

        return PromptValidationResult(
            valid=not errors,
            errors=errors,
            warnings=warnings,
            character_count=len(prompt),
        ).as_dict()
