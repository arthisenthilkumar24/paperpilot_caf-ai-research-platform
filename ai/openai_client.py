"""Deprecated compatibility module.

PaperPilot_CAF no longer uses OpenAI clients. Gemini access is implemented in
ai.gemini_client without import-time network calls.
"""

from ai.gemini_client import GeminiClient


__all__ = ["GeminiClient"]
