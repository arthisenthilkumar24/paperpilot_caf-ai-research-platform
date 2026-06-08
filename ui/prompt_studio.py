import streamlit as st

from ai.export_manager import ExportManager
from ai.prompt_builder import PromptBuilderEngine, ResearchTask
from ai.prompt_templates import PromptTemplateStore
from ai.research_generator import ResearchGenerator
from paperpilot.components import metric_card, page_header, section_label
from services.context_service import ContextService
from services.instruction_service import InstructionService


PROMPT_TYPES: dict[str, ResearchTask] = {
    "Research Draft": "research_draft",
    "Abstract Generator": "abstract",
    "Literature Review": "literature_review",
    "Methodology Generator": "methodology",
    "Research Questions": "research_questions",
    "Research Summary": "research_summary",
    "Citation Assistant": "citation_assistant",
    "Academic Outline": "academic_outline",
    "Custom Prompt": "custom",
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


def _persist_content(content: str, description: str, actor: str = "Prompt Studio") -> dict:
    context_service = ContextService()
    instruction_service = InstructionService()
    try:
        context_response = context_service.create_context(_context_to_answers(), actor=actor)
        if not context_response["success"]:
            return context_response
        context_id = context_response["data"]["context"]["context_id"]

        instruction_response = instruction_service.assemble_instruction(
            context_id=context_id,
            manual_content=content,
            manual_edit=True,
            actor=actor,
        )
        if not instruction_response["success"]:
            return instruction_response
        instruction_id = instruction_response["data"]["instruction_id"]

        version_response = instruction_service.create_version(
            instruction_id=instruction_id,
            content=content,
            change_description=description,
            actor=actor,
        )
        if not version_response["success"]:
            return version_response

        return {
            "success": True,
            "errors": [],
            "data": {
                "context_id": context_id,
                "instruction_id": instruction_id,
                "version_id": version_response["data"]["version_id"],
            },
        }
    finally:
        context_service.close()
        instruction_service.close()


def _init_prompt_studio_state() -> None:
    engine = PromptBuilderEngine()
    if "prompt_studio_prompt" not in st.session_state:
        st.session_state.prompt_studio_prompt = engine.build_prompt(
            st.session_state.context,
            "research_draft",
            user_request=st.session_state.context.get("task_objective", ""),
        )
    if "prompt_studio_editor" not in st.session_state:
        st.session_state.prompt_studio_editor = st.session_state.prompt_studio_prompt
    if "prompt_studio_pending_prompt" in st.session_state:
        st.session_state.prompt_studio_editor = st.session_state.pop("prompt_studio_pending_prompt")
        st.session_state.prompt_studio_prompt = st.session_state.prompt_studio_editor
    if "prompt_studio_output" not in st.session_state:
        st.session_state.prompt_studio_output = ""
    if "prompt_studio_metadata" not in st.session_state:
        st.session_state.prompt_studio_metadata = {}
    if "prompt_studio_regen_count" not in st.session_state:
        st.session_state.prompt_studio_regen_count = 0


def _render_context_panel() -> None:
    context = st.session_state.context
    section_label("CAF Context Information", "Governed source fields")
    metric_card("Context ID", context.get("context_id", "Unsaved"), "Active session context")
    st.markdown("<div class='spacer-md'></div>", unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="glass-panel prompt-meta-panel">
          <div><span>Objective</span><strong>{context.get("task_objective", "")}</strong></div>
          <div><span>Audience</span><strong>{context.get("target_audience", "")}</strong></div>
          <div><span>Tone</span><strong>{context.get("tone_style", "")}</strong></div>
          <div><span>Risk</span><strong>{context.get("risk_level", "")}</strong></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    section_label("Active Constraints", "Injected into prompts")
    for constraint in context.get("constraints", []):
        st.markdown(f"<span class='pill'>{constraint}</span>", unsafe_allow_html=True)

    section_label("Output Structure", "Academic section plan")
    st.code(context.get("output_structure", ""), language="text")


def _render_prompt_panel() -> tuple[str, ResearchTask]:
    engine = PromptBuilderEngine()
    store = PromptTemplateStore()
    templates = store.list_templates()

    section_label("Editable Master Prompt Builder", "CAF-assisted prompt engineering workspace")
    selected_label = st.selectbox("Prompt Type", list(PROMPT_TYPES.keys()), key="prompt_studio_type")
    prompt_type = PROMPT_TYPES[selected_label]
    user_request = st.text_area(
        "User Request",
        value=st.session_state.context.get("task_objective", ""),
        height=90,
        help="A concise request to combine with CAF constraints and governance.",
    )

    if templates:
        template_labels = ["None"] + [f"{item['name']} | {item['category']}" for item in templates]
        selected_template = st.selectbox("Prompt Templates", template_labels)
        if selected_template != "None" and st.button("Load Template", use_container_width=True):
            index = template_labels.index(selected_template) - 1
            st.session_state.prompt_studio_pending_prompt = templates[index]["prompt"]
            st.rerun()
    else:
        st.caption("No saved prompt templates yet.")

    if st.button("Generate Prompt", use_container_width=True):
        base_custom = st.session_state.prompt_studio_prompt if prompt_type == "custom" else ""
        generated_prompt = engine.build_prompt(
            st.session_state.context,
            prompt_type,
            user_request=user_request,
            custom_prompt=st.session_state.prompt_studio_editor if prompt_type == "custom" else base_custom,
        )
        st.session_state.prompt_studio_prompt = generated_prompt
        st.session_state.prompt_studio_editor = generated_prompt
        persist_response = _persist_content(
            st.session_state.prompt_studio_prompt,
            f"Prompt Studio generated {selected_label} prompt",
        )
        st.session_state.prompt_studio_metadata = {"prompt_version": persist_response.get("data", {})}

    prompt = st.text_area(
        "Editable Master Prompt",
        height=430,
        key="prompt_studio_editor",
        help="Edit freely. CAF governance rules can be reinjected with Generate Prompt or Refine Prompt.",
    )
    st.session_state.prompt_studio_prompt = prompt
    validation = engine.validate_prompt(prompt)
    st.markdown(
        f"<div class='save-state'>Characters: {validation['character_count']} | Validation: {'Pass' if validation['valid'] else 'Needs attention'}</div>",
        unsafe_allow_html=True,
    )
    for warning in validation["warnings"]:
        st.warning(warning)
    for error in validation["errors"]:
        st.error(error)

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("Refine Prompt", use_container_width=True):
            st.session_state.prompt_studio_pending_prompt = engine.apply_tone(
                engine.inject_constraints(prompt, st.session_state.context),
                st.session_state.context,
            )
            st.rerun()
    with c2:
        if st.button("Save Prompt Template", use_container_width=True):
            saved = engine.save_template(selected_label, selected_label, prompt)
            st.success(f"Saved template {saved['template_id']}")
    with c3:
        if st.button("Save as Version", use_container_width=True):
            response = _persist_content(prompt, f"Prompt Studio saved {selected_label} prompt version")
            if response["success"]:
                st.session_state.prompt_studio_metadata["prompt_version"] = response["data"]
                st.success("Prompt version saved.")
            else:
                st.error(response["errors"][0]["message"])

    return prompt, prompt_type


def _render_output_panel(prompt: str, prompt_type: ResearchTask) -> None:
    exporter = ExportManager()
    section_label("AI Output Preview", "Generated output remains human-reviewable")

    c1, c2 = st.columns(2)
    with c1:
        generate_clicked = st.button("Generate AI Output", use_container_width=True)
    with c2:
        regenerate_clicked = st.button("Regenerate Draft", use_container_width=True)

    if generate_clicked or regenerate_clicked:
        if regenerate_clicked:
            st.session_state.prompt_studio_regen_count += 1
        with st.spinner("Generating with Gemini under CAF governance..."):
            result = ResearchGenerator().generate_from_prompt(prompt, prompt_type)
        if not result["success"]:
            st.session_state.prompt_studio_metadata["last_error"] = result["errors"][0]["message"]
            st.error(result["errors"][0]["message"])
        else:
            output = result["data"]["generated_output"]
            output_version = _persist_content(output, f"Prompt Studio Gemini {prompt_type} output")
            prompt_version = _persist_content(prompt, f"Prompt Studio source prompt for {prompt_type}")
            st.session_state.prompt_studio_output = output
            metadata = result["data"]["version_metadata"]
            metadata["output_version"] = output_version.get("data", {})
            metadata["prompt_version"] = prompt_version.get("data", {})
            metadata["regeneration_count"] = st.session_state.prompt_studio_regen_count
            st.session_state.prompt_studio_metadata = metadata

    output = st.session_state.prompt_studio_output
    if output:
        tab_rendered, tab_raw = st.tabs(["Rendered", "Raw"])
        with tab_rendered:
            st.markdown(output)
        with tab_raw:
            st.text_area("AI output raw", value=output, height=360, label_visibility="collapsed")
    else:
        st.info("Generate AI output to preview a structured research draft here.")

    section_label("Version Metadata", "Prompt and output traceability")
    st.json(st.session_state.prompt_studio_metadata)

    txt = exporter.as_text("PaperPilot_CAF Prompt Studio Export", prompt, output)
    md = exporter.as_markdown("PaperPilot_CAF Prompt Studio Export", prompt, output)
    st.download_button("Export Output TXT", data=txt, file_name="paperpilot_prompt_studio.txt", mime="text/plain", use_container_width=True)
    st.download_button("Export Output Markdown", data=md, file_name="paperpilot_prompt_studio.md", mime="text/markdown", use_container_width=True)


def render_prompt_studio() -> None:
    _init_prompt_studio_state()
    page_header(
        "Prompt Studio",
        "Structured prompt engineering and Gemini-assisted research generation under CAF governance.",
        "Editable prompts, reusable templates, versions, and audit traceability.",
    )
    st.markdown(
        "<div class='guardrail-strip'><span>Human-controlled</span><span>Not a chatbot</span><span>CAF constraints injected</span><span>Version tracked</span><span>Audit-ready</span></div>",
        unsafe_allow_html=True,
    )

    left, center, right = st.columns([0.82, 1.22, 1.06])
    with left:
        _render_context_panel()
    with center:
        prompt, prompt_type = _render_prompt_panel()
    with right:
        _render_output_panel(prompt, prompt_type)
