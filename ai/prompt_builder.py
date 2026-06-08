from typing import Any, Literal


ResearchTask = Literal[
    "research_draft",
    "abstract",
    "literature_review",
    "methodology",
    "research_questions",
    "research_summary",
    "citation_assistant",
    "academic_outline",
    "custom",
    "draft",
    "outline",
]


class ResearchPromptBuilder:
    """Converts CAF context objects into governed AI-ready research prompts."""

    TASK_INSTRUCTIONS: dict[ResearchTask, str] = {
        "research_draft": "Generate a structured academic research draft.",
        "draft": "Generate a structured academic research draft.",
        "abstract": "Generate a concise academic abstract.",
        "literature_review": "Generate a structured literature review with themes, gaps, and human-validation notes.",
        "methodology": "Generate a methodology suggestion section with human-review notes.",
        "research_questions": "Generate research questions and sub-questions suitable for academic review.",
        "research_summary": "Generate a concise academic research summary.",
        "citation_assistant": "Generate citation-planning guidance without inventing citations or sources.",
        "academic_outline": "Generate a structured academic paper outline.",
        "outline": "Generate a structured academic paper outline.",
        "custom": "Follow the user's custom prompt while preserving CAF governance rules.",
    }

    def build(self, context: dict[str, Any], task_type: ResearchTask = "draft") -> str:
        normalized = self._normalize_context(context)
        constraints = self._render_list(normalized["constraints"])
        output_sections = self._render_list(normalized["output_structure"])
        task_instruction = self.TASK_INSTRUCTIONS[task_type]

        return f"""You are an academic research drafting assistant operating inside PaperPilot_CAF.

CAF remains the governance layer. You must follow the supplied context exactly.
Do not act as a chatbot. Do not ask follow-up questions. Do not rank options. Do not make autonomous decisions.

Generation Task:
{task_instruction}

Task Objective:
{normalized["objective"]}

Target Audience:
{normalized["audience"]}

Tone and Style:
{normalized["tone"]}

Constraints:
{constraints}

Expected Output Sections:
{output_sections}

Risk Level:
{normalized["risk_level"]}

Required Behavior:
- Preserve the provided structure and constraints.
- Use academic formatting with clear section headings.
- Avoid speculative claims and unsupported certainty.
- Mark assumptions explicitly as "Requires human validation" when unavoidable.
- Do not invent citations, study results, datasets, author names, institutions, or numeric findings.
- Keep the output suitable for human review and version tracking.
"""

    def _normalize_context(self, context: dict[str, Any]) -> dict[str, Any]:
        output_structure = context.get("output_structure") or context.get("output_format") or []
        if isinstance(output_structure, str):
            output_structure = [item.strip() for item in output_structure.split(",") if item.strip()]

        return {
            "objective": context.get("objective") or context.get("task_objective") or "",
            "audience": context.get("audience") or context.get("target_audience") or "",
            "tone": context.get("tone") or context.get("tone_style") or "",
            "constraints": context.get("constraints") or [],
            "output_structure": output_structure,
            "risk_level": context.get("risk_level") or "",
        }

    def _render_list(self, items: list[Any]) -> str:
        if not items:
            return "- Not specified by CAF context"
        return "\n".join(f"- {item}" for item in items)


def build_research_prompt(context: dict[str, Any], task_type: ResearchTask = "draft") -> str:
    return ResearchPromptBuilder().build(context, task_type)


class PromptBuilderEngine:
    """Modular prompt engineering engine for the Prompt Studio workspace."""

    def __init__(self) -> None:
        self.research_builder = ResearchPromptBuilder()

    def build_prompt(
        self,
        context: dict[str, Any],
        prompt_type: ResearchTask,
        user_request: str = "",
        custom_prompt: str = "",
    ) -> str:
        base = custom_prompt.strip() if prompt_type == "custom" and custom_prompt.strip() else self.research_builder.build(context, prompt_type)
        if user_request.strip():
            base = f"User Request:\n{user_request.strip()}\n\n{base}"
        return self.apply_tone(self.inject_constraints(base, context), context)

    def inject_constraints(self, prompt: str, context: dict[str, Any]) -> str:
        normalized = self.research_builder._normalize_context(context)
        constraints = self.research_builder._render_list(normalized["constraints"])
        governance = f"""CAF Governance Rules:
- Human-reviewed output only.
- No autonomous decisions.
- No ranking, scoring, or best-option selection.
- Do not invent citations, datasets, results, or numeric findings.
- Preserve user-provided constraints.

CAF Constraints:
{constraints}
"""
        if "CAF Governance Rules:" in prompt:
            return prompt
        return f"{prompt.strip()}\n\n{governance}"

    def apply_tone(self, prompt: str, context: dict[str, Any]) -> str:
        normalized = self.research_builder._normalize_context(context)
        tone = normalized["tone"] or "Professional and implementation-oriented"
        output_structure = self.research_builder._render_list(normalized["output_structure"])
        tone_block = f"""Tone:
{tone}

Expected Output:
{output_structure}

Review Requirement:
The generated output is a draft for human review and version tracking.
"""
        if "Review Requirement:" in prompt:
            return prompt
        return f"{prompt.strip()}\n\n{tone_block}"

    def validate_prompt(self, prompt: str) -> dict[str, Any]:
        from ai.prompt_validator import PromptValidator

        return PromptValidator().validate(prompt)

    def save_template(self, name: str, category: str, prompt: str) -> dict[str, Any]:
        from ai.prompt_templates import PromptTemplateStore

        return PromptTemplateStore().save_template(name=name, category=category, prompt=prompt)

    def generate_output(self, prompt: str) -> dict[str, Any]:
        from ai.gemini_client import GeminiClient

        result = GeminiClient().generate(prompt)
        if not result.success:
            return {"success": False, "errors": [{"message": result.error}], "data": {"model": result.model}}
        return {"success": True, "errors": [], "data": {"generated_output": result.text, "model": result.model}}
