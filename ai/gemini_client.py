import os
import time
from dataclasses import dataclass
from typing import Any

from dotenv import load_dotenv


DEFAULT_GEMINI_MODEL = "gemini-1.5-flash"


@dataclass(frozen=True)
class GeminiResult:
    success: bool
    text: str = ""
    error: str | None = None
    model: str = DEFAULT_GEMINI_MODEL


class GeminiClient:
    """Small, lazy Gemini API wrapper with clean Streamlit-facing errors."""

    def __init__(
        self,
        model_name: str = DEFAULT_GEMINI_MODEL,
        temperature: float = 0.3,
        max_retries: int = 2,
        retry_delay_seconds: float = 1.0,
    ) -> None:
        load_dotenv()
        self.model_name = model_name
        self.temperature = temperature
        self.max_retries = max_retries
        self.retry_delay_seconds = retry_delay_seconds
        self.api_key = os.getenv("GEMINI_API_KEY", "").strip()

    def _load_sdk(self) -> Any:
        try:
            import google.generativeai as genai
        except ImportError as exc:
            raise RuntimeError("google-generativeai is not installed. Run: pip install -r requirements.txt") from exc
        return genai

    def generate(self, prompt: str) -> GeminiResult:
        if not self.api_key:
            return GeminiResult(
                success=False,
                error="Missing GEMINI_API_KEY. Add it to your .env file and restart Streamlit.",
                model=self.model_name,
            )

        try:
            genai = self._load_sdk()
            genai.configure(api_key=self.api_key)
            model = genai.GenerativeModel(
                self.model_name,
                generation_config={"temperature": self.temperature},
            )
        except Exception as exc:
            return GeminiResult(success=False, error=f"Gemini configuration failed: {exc}", model=self.model_name)

        last_error: str | None = None
        for attempt in range(self.max_retries + 1):
            try:
                response = model.generate_content(prompt)
                text = getattr(response, "text", "") or ""
                if not text.strip():
                    return GeminiResult(
                        success=False,
                        error="Gemini returned an empty response. Try again or revise the structured prompt.",
                        model=self.model_name,
                    )
                return GeminiResult(success=True, text=text.strip(), model=self.model_name)
            except Exception as exc:
                last_error = str(exc)
                if attempt < self.max_retries:
                    time.sleep(self.retry_delay_seconds * (attempt + 1))

        return GeminiResult(
            success=False,
            error=f"Gemini request failed. Check API key, quota, and internet connection. Details: {last_error}",
            model=self.model_name,
        )
