import streamlit as st

from paperpilot.components import card, metric_card, page_header, render_audit_log, render_guardrail_strip, section_label
from paperpilot.data import AUDIT_EVENTS, WORKSPACE_METRICS


def render_dashboard() -> None:
    page_header(
        "PaperPilot_CAF",
        "Context Assembly Framework for deterministic instruction structuring.",
        "Workspace: Research Ops / CAF-Internal",
    )
    render_guardrail_strip()

    cols = st.columns(5)
    for col, item in zip(cols, WORKSPACE_METRICS):
        with col:
            metric_card(item["label"], item["value"], item["caption"])

    st.markdown("<div class='spacer-lg'></div>", unsafe_allow_html=True)
    left, right = st.columns([1.4, 1])
    with left:
        section_label("Workflow Modules", "Controlled assembly surfaces")
        modules = [
            ("New Context Session", "Collect and validate structured research inputs.", "Ready"),
            ("Saved Instructions", "Review assembled instruction artifacts.", "23 saved"),
            ("Version History", "Inspect immutable changes and rollback candidates.", "12 versions"),
            ("Variants", "Compare structural alternatives without automatic ranking.", "4 active"),
            ("Feedback Analytics", "Capture human evaluation signals and edits.", "Live"),
            ("Iteration Tracking", "Trace context lineage and regeneration events.", "Audited"),
        ]
        grid = st.columns(2)
        for idx, module in enumerate(modules):
            with grid[idx % 2]:
                card(module[0], module[1], badge=module[2])

    with right:
        section_label("Current Assembly State", "Transparent system status")
        st.markdown(
            """
            <div class="glass-panel state-panel">
              <div class="state-row"><span>Context ID</span><strong>CTX-CAF-0427</strong></div>
              <div class="state-row"><span>Template</span><strong>Research Brief v3</strong></div>
              <div class="state-row"><span>Human Review</span><strong>Required</strong></div>
              <div class="state-row"><span>Automation Policy</span><strong>Disabled</strong></div>
              <div class="state-row"><span>Variant Ranking</span><strong>Not Supported</strong></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div class='spacer-md'></div>", unsafe_allow_html=True)
        render_audit_log(AUDIT_EVENTS[:4])

