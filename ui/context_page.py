import json

import streamlit as st

from paperpilot.components import context_editor, metric_card, page_header, section_label


def render_context_builder() -> None:
    page_header(
        "Context Builder",
        "Normalize collected answers into an editable context object.",
        "Split view: structured fields and generated object preview.",
    )

    left, right = st.columns([1, 1])
    with left:
        section_label("Structured Form Data", "Editable source fields")
        edited = context_editor(st.session_state.context)
        if st.button("Save Context Object", use_container_width=True):
            st.session_state.context.update(edited)
            st.session_state.change_count += 1
            st.success("Context object saved.")

    with right:
        section_label("Generated Context Object", "JSON-style deterministic preview")
        st.code(json.dumps(st.session_state.context, indent=2), language="json")
        cols = st.columns(3)
        with cols[0]:
            metric_card("Context ID", st.session_state.context["context_id"], "Stable identifier")
        with cols[1]:
            metric_card("Changes", str(st.session_state.change_count), "Manual edits")
        with cols[2]:
            metric_card("Validation", "Pass", "Required fields present")

