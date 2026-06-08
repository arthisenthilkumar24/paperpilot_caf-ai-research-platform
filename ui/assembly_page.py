import streamlit as st

from paperpilot.components import card, page_header, section_label
from paperpilot.data import TEMPLATE_BLOCKS


def assemble_instruction() -> str:
    ctx = st.session_state.context
    blocks = [
        f"Objective: {ctx['task_objective']}",
        f"Audience: {ctx['target_audience']}",
        f"Tone: {ctx['tone_style']}",
        f"Constraints: {', '.join(ctx['constraints'])}",
        f"Output Structure: {ctx['output_structure']}",
        f"Risk Level: {ctx['risk_level']}",
        f"Review Escalation: {ctx.get('review_escalation') or 'None'}",
        "Policy: CAF structures supplied inputs only. It does not infer, optimize, rank, or decide.",
    ]
    return "\n\n".join(blocks)


def render_instruction_assembly() -> None:
    page_header(
        "Instruction Assembly",
        "Three-panel workspace for transparent template-based assembly.",
        "Every assembled block is traceable to context fields.",
    )

    p1, p2, p3 = st.columns([0.95, 1.05, 1.2])
    with p1:
        section_label("Context Fields", "Normalized values")
        for key, value in st.session_state.context.items():
            st.markdown(f"<div class='field-row'><span>{key}</span><strong>{value}</strong></div>", unsafe_allow_html=True)

    with p2:
        section_label("Template Structure", "Placeholder map")
        for block in TEMPLATE_BLOCKS:
            card(block["name"], block["placeholder"], badge=block["source"])

    with p3:
        section_label("Final Assembled Instruction", "Manual edit enabled")
        final_text = st.text_area("Assembled output", value=assemble_instruction(), height=430, label_visibility="collapsed")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.button("Copy", use_container_width=True)
        with c2:
            if st.button("Save Version", use_container_width=True):
                st.session_state.saved_instruction = final_text
                st.success("Version saved for human review.")
        with c3:
            if st.button("Regenerate", use_container_width=True):
                st.session_state.regen_count += 1
                st.info("Template reassembled from current context.")
        st.markdown(
            f"<div class='save-state'>Regeneration count: {st.session_state.regen_count} | Decision policy: human-controlled</div>",
            unsafe_allow_html=True,
        )
        st.download_button(
            "Export Instruction",
            data=final_text,
            file_name="paperpilot_caf_instruction.txt",
            mime="text/plain",
            use_container_width=True,
        )
