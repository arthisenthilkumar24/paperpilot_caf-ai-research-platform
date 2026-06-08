from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


QuestionType = Literal["text", "select", "multi-select", "textarea", "multiselect"]


class ServiceResponse(BaseModel):
    success: bool
    data: dict[str, Any] | list[Any] | None = None
    errors: list[dict[str, Any]] = Field(default_factory=list)


class QuestionSchema(BaseModel):
    question_id: str
    label: str
    type: QuestionType
    required: bool = False
    category: str
    options: list[str] | None = None
    visible_when: dict[str, Any] | None = None


class AnswerPayload(BaseModel):
    answers: dict[str, Any]


class ContextPayload(BaseModel):
    context_id: str | None = None
    task_objective: str = ""
    target_audience: str = ""
    tone_style: str = ""
    constraints: list[str] = Field(default_factory=list)
    output_structure: str = ""
    risk_level: str = ""
    review_escalation: str = ""
    template_id: str = "TPL-RESEARCH-V3"

    @field_validator("constraints", mode="before")
    @classmethod
    def normalize_constraints(cls, value: Any) -> list[str]:
        if value is None:
            return []
        if isinstance(value, list):
            return [str(item) for item in value]
        return [str(value)]


class InstructionCreate(BaseModel):
    context_id: str
    template_id: str = "TPL-RESEARCH-V3"
    manual_content: str | None = None
    manual_edit: bool = False


class VersionCreate(BaseModel):
    instruction_id: str
    content: str
    change_description: str
    parent_version_id: str | None = None


class VariantCreate(BaseModel):
    context_id: str
    instruction_id: str
    name: str
    structure: list[str]
    parent_variant_id: str | None = None


class FeedbackCreate(BaseModel):
    context_id: str | None = None
    instruction_id: str | None = None
    variant_id: str | None = None
    rating: int = Field(ge=1, le=5)
    tags: list[str] = Field(default_factory=list)
    manual_edit_flag: bool = False
    regeneration_count: int = Field(default=0, ge=0)
    completion_time_seconds: int | None = Field(default=None, ge=0)


class OrmModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)
