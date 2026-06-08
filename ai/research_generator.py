from typing import Any

from ai.gemini_client import GeminiClient
from ai.prompt_builder import ResearchPromptBuilder, ResearchTask
from ai.response_formatter import format_generation_response


class ResearchGenerator:
    def __init__(self, client: GeminiClient | None = None, prompt_builder: ResearchPromptBuilder | None = None) -> None:
        self.client = client or GeminiClient()
        self.prompt_builder = prompt_builder or ResearchPromptBuilder()

    def generate(self, context: dict[str, Any], task_type: ResearchTask = "draft") -> dict[str, Any]:
        prompt = self.prompt_builder.build(context, task_type)
        return self.generate_from_prompt(prompt, task_type)

    def generate_from_prompt(self, prompt: str, task_type: ResearchTask = "custom") -> dict[str, Any]:
        result = self.client.generate(prompt)
        if not result.success:
            return {
                "success": False,
                "errors": [{"error": "gemini_generation_failed", "message": result.error}],
                "data": {"prompt_used": prompt, "model": result.model, "task_type": task_type},
            }

        return {
            "success": True,
            "errors": [],
            "data": format_generation_response(
                prompt_used=prompt,
                generated_output=result.text,
                model=result.model,
                task_type=task_type,
            ),
        }
