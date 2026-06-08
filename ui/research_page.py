import streamlit as st

from ai.prompt_builder import ResearchTask, build_research_prompt
from ai.research_generator import ResearchGenerator
from paperpilot.components import page_header, section_label
from services.context_service import ContextService
from services.instruction_service import InstructionService


TASK_LABELS: dict[str, ResearchTask] = {
    "Generate Research Draft": "draft",
    "Generate Abstract": "abstract",
    "Generate Methodology": "methodology",
}


def _context_to_answers() -> dict:
    context = st.session_state.context
    answers = {
        "task_objective": context.get("task_objective", ""),
        "target_audience": context.get("target_audience", ""),
        "tone_style": context.get("tone_style", ""),
        "constraints": context.get("constraints", []),
        "output_structure": context.get("output_structure", ""),
        "risk_level": context.get("risk_level", ""),
    }
    if answers["risk_level"] in {"High", "Critical"}:
        answers["review_escalation"] = context.get("review_escalation", "")
    return answers


def _persist_ai_generation(generated_output: str, task_type: ResearchTask) -> dict:
    context_service = ContextService()
    instruction_service = InstructionService()
    try:
        context_response = context_service.create_context(_context_to_answers(), actor="AI Research Generator")
        if not context_response["success"]:
            return context_response

        context_id = context_response["data"]["context"]["context_id"]
        instruction_response = instruction_service.assemble_instruction(
            context_id=context_id,
            manual_content=generated_output,
            manual_edit=True,
            actor="AI Research Generator",
        )
        if not instruction_response["success"]:
            return instruction_response

        instruction_id = instruction_response["data"]["instruction_id"]
        version_response = instruction_service.create_version(
            instruction_id=instruction_id,
            content=generated_output,
            change_description=f"Gemini-assisted {task_type} generation",
            actor="AI Research Generator",
        )
        if not version_response["success"]:
            return version_response

        return {
            "success": True,
            "data": {
                "context_id": context_id,
                "instruction_id": instruction_id,
                "version_id": version_response["data"]["version_id"],
            },
            "errors": [],
        }
    finally:
        context_service.close()
        instruction_service.close()


def _generate(task_type: ResearchTask) -> None:
    generator = ResearchGenerator()
    result = generator.generate(st.session_state.context, task_type)
    if not result["success"]:
        st.session_state.ai_generation_result = result
        return

    persist_response = _persist_ai_generation(result["data"]["generated_output"], task_type)
    if persist_response["success"]:
        metadata = result["data"]["version_metadata"]
        metadata["context_id"] = persist_response["data"]["context_id"]
        metadata["instruction_id"] = persist_response["data"]["instruction_id"]
        metadata["version_id"] = persist_response["data"]["version_id"]
    else:
        result["success"] = False
        result["errors"] = persist_response["errors"]

    st.session_state.ai_generation_result = result


def render_ai_research_generator() -> None:
    page_header(
        "AI Research Generator",
        "Gemini-assisted academic drafting from CAF-governed structured context.",
        "Human-controlled generation with version and audit tracking.",
    )

    st.markdown(
        "<div class='guardrail-strip'><span>Not a chatbot</span><span>CAF-governed prompt</span><span>Human-reviewed output</span><span>Version tracked</span></div>",
        unsafe_allow_html=True,
    )

    left, right = st.columns([0.95, 1.05])
    with left:
        section_label("CAF Structured Prompt", "Generated from current context")
        selected_task = st.selectbox("Generation type", list(TASK_LABELS.keys()))
        task_type = TASK_LABELS[selected_task]
        prompt = build_research_prompt(st.session_state.context, task_type)
        st.code(prompt, language="text")

        cols = st.columns(3)
        for col, label in zip(cols, TASK_LABELS):
            with col:
                if st.button(label, use_container_width=True):
                    _generate(TASK_LABELS[label])

    with right:
        section_label("AI Output", "Gemini response saved as a human-reviewable version")
        result = st.session_state.get("ai_generation_result")
        if not result:
            st.info("Choose a generation action to create a structured academic output from the current CAF context.")
            return

        if not result["success"]:
            for error in result["errors"]:
                st.error(error["message"])
            prompt_used = result.get("data", {}).get("prompt_used")
            if prompt_used:
                section_label("Prompt Used", "Shown for transparent debugging")
                st.code(prompt_used, language="text")
            return

        st.text_area(
            "Generated output",
            value=result["data"]["generated_output"],
            height=460,
            label_visibility="collapsed",
        )

        section_label("Version Metadata", "Recorded generation details")
        st.json(result["data"]["version_metadata"])
