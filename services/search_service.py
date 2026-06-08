import json
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from config.settings import CONTEXT_STORAGE, FEEDBACK_STORAGE, INSTRUCTION_STORAGE, PROMPT_TEMPLATE_STORAGE, TEMPLATES_PATH, VARIANT_STORAGE
from database.db import SessionLocal, init_db
from database.models import AuditLog, Context, Instruction, Variant, Version
from utils.helpers import load_json


@dataclass(frozen=True)
class SearchResult:
    result_id: str
    title: str
    module_type: str
    timestamp: str
    preview: str
    page: str
    score: float

    def as_dict(self) -> dict[str, Any]:
        return {
            "result_id": self.result_id,
            "title": self.title,
            "module_type": self.module_type,
            "timestamp": self.timestamp,
            "preview": self.preview,
            "page": self.page,
            "score": self.score,
        }


class SearchService:
    """Unified local search across SQLite records and JSON-backed artifacts."""

    CATEGORY_ALIASES = {
        "All": None,
        "Contexts": {"Context"},
        "Instructions": {"Instruction", "Version", "Variant"},
        "AI Outputs": {"AI Output"},
        "Templates": {"Prompt Template", "Template"},
        "Audit Logs": {"Audit Log"},
    }

    def __init__(self, session: Session | None = None) -> None:
        init_db()
        self.session = session or SessionLocal()
        self._owns_session = session is None

    def close(self) -> None:
        if self._owns_session:
            self.session.close()

    def search_all(self, query: str, category: str = "All", limit: int = 12) -> list[dict[str, Any]]:
        clean_query = query.strip()
        if not clean_query:
            return []

        results: list[SearchResult] = []
        results.extend(self.search_contexts(clean_query))
        results.extend(self.search_instructions(clean_query))
        results.extend(self.search_versions(clean_query))
        results.extend(self.search_variants(clean_query))
        results.extend(self.search_templates(clean_query))
        results.extend(self.search_ai_outputs(clean_query))
        results.extend(self.search_audit_logs(clean_query))

        allowed = self.CATEGORY_ALIASES.get(category)
        if allowed is not None:
            results = [result for result in results if result.module_type in allowed]

        deduped = {result.result_id: result for result in results}
        ranked = sorted(deduped.values(), key=lambda item: item.score, reverse=True)
        return [result.as_dict() for result in ranked[:limit]]

    def build_index(self) -> list[SearchResult]:
        """Create a unified searchable index for discovery and debugging."""
        return [
            *self.search_contexts(""),
            *self.search_instructions(""),
            *self.search_versions(""),
            *self.search_variants(""),
            *self.search_templates(""),
            *self.search_ai_outputs(""),
            *self.search_audit_logs(""),
        ]

    def search_contexts(self, query: str) -> list[SearchResult]:
        contexts = self.session.scalars(select(Context).order_by(Context.created_at.desc())).all()
        results: list[SearchResult] = []
        for context in contexts:
            text = json.dumps(context.payload, sort_keys=True)
            score = self._score(query, text)
            if score:
                objective = context.payload.get("task_objective") or context.payload.get("objective") or context.context_id
                results.append(
                    SearchResult(
                        result_id=f"context:{context.context_id}",
                        title=str(objective),
                        module_type="Context",
                        timestamp=context.created_at.isoformat(),
                        preview=self._snippet(text, query),
                        page="Context Builder",
                        score=score,
                    )
                )
        for path in self._json_files(CONTEXT_STORAGE):
            payload = load_json(path)
            text = json.dumps(payload, sort_keys=True)
            score = self._score(query, text)
            context_id = payload.get("context_id", path.stem)
            if score and not any(item.result_id == f"context:{context_id}" for item in results):
                title = payload.get("task_objective") or payload.get("objective") or context_id
                results.append(
                    SearchResult(
                        result_id=f"context:{context_id}",
                        title=str(title),
                        module_type="Context",
                        timestamp=payload.get("updated_at") or payload.get("created_at") or "",
                        preview=self._snippet(text, query),
                        page="Context Builder",
                        score=score,
                    )
                )
        return results

    def search_instructions(self, query: str) -> list[SearchResult]:
        instructions = self.session.scalars(select(Instruction).order_by(Instruction.created_at.desc())).all()
        results = [
            SearchResult(
                result_id=f"instruction:{item.instruction_id}",
                title=f"Instruction {item.instruction_id}",
                module_type="Instruction",
                timestamp=item.created_at.isoformat(),
                preview=self._snippet(item.content, query),
                page="Instruction Assembly",
                score=score,
            )
            for item in instructions
            if (score := self._score(query, item.content))
        ]
        for path in self._json_files(INSTRUCTION_STORAGE):
            payload = load_json(path)
            text = json.dumps(payload, sort_keys=True)
            instruction_id = payload.get("instruction_id", path.stem)
            score = self._score(query, text)
            if score and not any(item.result_id == f"instruction:{instruction_id}" for item in results):
                results.append(
                    SearchResult(
                        result_id=f"instruction:{instruction_id}",
                        title=f"Instruction {instruction_id}",
                        module_type="Instruction",
                        timestamp=payload.get("updated_at") or payload.get("created_at") or "",
                        preview=self._snippet(text, query),
                        page="Instruction Assembly",
                        score=score,
                    )
                )
        return results

    def search_versions(self, query: str) -> list[SearchResult]:
        versions = self.session.scalars(select(Version).order_by(Version.created_at.desc())).all()
        results: list[SearchResult] = []
        for version in versions:
            text = f"{version.change_description}\n{version.content}"
            score = self._score(query, text)
            if score:
                results.append(
                    SearchResult(
                        result_id=f"version:{version.version_id}",
                        title=f"{version.version_id} | {version.change_description}",
                        module_type="Version",
                        timestamp=version.created_at.isoformat(),
                        preview=self._snippet(text, query),
                        page="Version Control",
                        score=score,
                    )
                )
        return results

    def search_variants(self, query: str) -> list[SearchResult]:
        variants = self.session.scalars(select(Variant).order_by(Variant.created_at.desc())).all()
        results: list[SearchResult] = []
        for variant in variants:
            text = f"{variant.name}\n{' '.join(variant.structure)}\n{variant.content}"
            score = self._score(query, text)
            if score:
                results.append(
                    SearchResult(
                        result_id=f"variant:{variant.variant_id}",
                        title=variant.name,
                        module_type="Variant",
                        timestamp=variant.created_at.isoformat(),
                        preview=self._snippet(text, query),
                        page="Variants",
                        score=score,
                    )
                )
        for path in self._json_files(VARIANT_STORAGE):
            payload = load_json(path)
            text = json.dumps(payload, sort_keys=True)
            variant_id = payload.get("variant_id", path.stem)
            score = self._score(query, text)
            if score and not any(item.result_id == f"variant:{variant_id}" for item in results):
                results.append(
                    SearchResult(
                        result_id=f"variant:{variant_id}",
                        title=payload.get("name", variant_id),
                        module_type="Variant",
                        timestamp=payload.get("created_at", ""),
                        preview=self._snippet(text, query),
                        page="Variants",
                        score=score,
                    )
                )
        return results

    def search_templates(self, query: str) -> list[SearchResult]:
        results: list[SearchResult] = []
        for path in self._json_files(PROMPT_TEMPLATE_STORAGE):
            payload = load_json(path)
            text = json.dumps(payload, sort_keys=True)
            score = self._score(query, text)
            if score:
                results.append(
                    SearchResult(
                        result_id=f"template:{payload.get('template_id', path.stem)}",
                        title=payload.get("name", path.stem),
                        module_type="Prompt Template",
                        timestamp=payload.get("updated_at") or payload.get("created_at") or "",
                        preview=self._snippet(text, query),
                        page="Prompt Studio",
                        score=score,
                    )
                )
        if TEMPLATES_PATH.exists():
            payload = load_json(TEMPLATES_PATH)
            templates = payload if isinstance(payload, list) else payload.get("templates", [])
            for index, template in enumerate(templates):
                text = json.dumps(template, sort_keys=True)
                score = self._score(query, text)
                if score:
                    template_id = template.get("template_id") or template.get("id") or f"config-template-{index + 1}"
                    results.append(
                        SearchResult(
                            result_id=f"template:{template_id}",
                            title=template.get("name") or template.get("title") or str(template_id),
                            module_type="Template",
                            timestamp=template.get("updated_at") or template.get("created_at") or "",
                            preview=self._snippet(text, query),
                            page="Prompt Studio",
                            score=score,
                        )
                    )
        return results

    def search_ai_outputs(self, query: str) -> list[SearchResult]:
        results: list[SearchResult] = []
        for path in self._json_files(INSTRUCTION_STORAGE):
            payload = load_json(path)
            text = json.dumps(payload, sort_keys=True)
            if "gemini" not in text.lower() and "ai" not in text.lower() and "generated" not in text.lower():
                continue
            score = self._score(query, text)
            if score:
                results.append(
                    SearchResult(
                        result_id=f"ai-output:{path.stem}",
                        title=f"AI Output {path.stem}",
                        module_type="AI Output",
                        timestamp=payload.get("created_at", ""),
                        preview=self._snippet(text, query),
                        page="AI Research Generator",
                        score=score,
                    )
                )
        versions = self.session.scalars(select(Version).order_by(Version.created_at.desc())).all()
        for version in versions:
            marker = f"{version.change_description}\n{version.content}"
            if not any(token in marker.lower() for token in ("gemini", "ai", "generated", "research draft", "abstract", "methodology")):
                continue
            score = self._score(query, marker)
            if score:
                results.append(
                    SearchResult(
                        result_id=f"ai-output-version:{version.version_id}",
                        title=f"AI Output {version.version_id}",
                        module_type="AI Output",
                        timestamp=version.created_at.isoformat(),
                        preview=self._snippet(marker, query),
                        page="AI Research Generator",
                        score=score,
                    )
                )
        return results

    def search_audit_logs(self, query: str) -> list[SearchResult]:
        logs = self.session.scalars(select(AuditLog).order_by(AuditLog.created_at.desc())).all()
        results: list[SearchResult] = []
        for log in logs:
            text = f"{log.actor}\n{log.action}\n{log.artifact_type}\n{log.artifact_id}\n{json.dumps(log.details, sort_keys=True)}"
            score = self._score(query, text)
            if score:
                results.append(
                    SearchResult(
                        result_id=f"audit:{log.audit_id}",
                        title=f"{log.action} | {log.artifact_type}",
                        module_type="Audit Log",
                        timestamp=log.created_at.isoformat(),
                        preview=self._snippet(text, query),
                        page="Audit Trail",
                        score=score,
                    )
                )
        return results

    def recent_items(self, limit: int = 5) -> list[dict[str, Any]]:
        logs = self.session.scalars(select(AuditLog).order_by(AuditLog.created_at.desc()).limit(limit)).all()
        return [
            SearchResult(
                result_id=f"recent:{log.audit_id}",
                title=f"{log.action} | {log.artifact_type}",
                module_type="Recent",
                timestamp=log.created_at.isoformat(),
                preview=f"{log.actor} updated {log.artifact_id}",
                page="Audit Trail",
                score=1,
            ).as_dict()
            for log in logs
        ]

    def _json_files(self, directory: Path) -> list[Path]:
        directory.mkdir(parents=True, exist_ok=True)
        return sorted(directory.glob("*.json"), reverse=True)

    def _score(self, query: str, text: str) -> float:
        if not query.strip():
            return 1.0
        haystack = text.lower()
        needle = query.lower()
        if needle in haystack:
            return 1.0 + min(len(needle) / max(len(haystack), 1), 0.25)

        words = [word for word in needle.split() if word]
        if words:
            hits = sum(1 for word in words if word in haystack)
            partial_hits = sum(1 for word in words if len(word) >= 3 and any(token.startswith(word) or word in token for token in haystack.split()))
            if hits == len(words):
                return 0.9
            if hits or partial_hits:
                return 0.58 + ((hits + partial_hits * 0.7) / len(words)) * 0.22

        sample = haystack[:2000]
        ratio = SequenceMatcher(None, needle, sample).ratio()
        return ratio if ratio >= 0.28 else 0.0

    def _snippet(self, text: str, query: str, radius: int = 85) -> str:
        compact = " ".join(text.split())
        lower = compact.lower()
        index = lower.find(query.lower())
        if index == -1:
            return compact[: radius * 2].strip()
        start = max(index - radius, 0)
        end = min(index + len(query) + radius, len(compact))
        prefix = "..." if start > 0 else ""
        suffix = "..." if end < len(compact) else ""
        return f"{prefix}{compact[start:end].strip()}{suffix}"


def search_all(query: str, category: str = "All", limit: int = 12) -> list[dict[str, Any]]:
    service = SearchService()
    try:
        return service.search_all(query, category=category, limit=limit)
    finally:
        service.close()


def search_contexts(query: str) -> list[dict[str, Any]]:
    service = SearchService()
    try:
        return [item.as_dict() for item in service.search_contexts(query)]
    finally:
        service.close()


def search_versions(query: str) -> list[dict[str, Any]]:
    service = SearchService()
    try:
        return [item.as_dict() for item in service.search_versions(query)]
    finally:
        service.close()


def search_templates(query: str) -> list[dict[str, Any]]:
    service = SearchService()
    try:
        return [item.as_dict() for item in service.search_templates(query)]
    finally:
        service.close()


def search_ai_outputs(query: str) -> list[dict[str, Any]]:
    service = SearchService()
    try:
        return [item.as_dict() for item in service.search_ai_outputs(query)]
    finally:
        service.close()
