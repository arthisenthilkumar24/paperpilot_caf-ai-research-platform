import streamlit as st

from paperpilot.components import page_header, render_audit_log
from paperpilot.data import AUDIT_EVENTS


def render_audit_trail() -> None:
    page_header(
        "Iteration & Audit Trail",
        "Complete workflow lineage, action logs, and regeneration trace.",
        "Traceability view for controlled engineering review.",
    )
    st.markdown(
        """
        <div class="lineage">
          <div class="node root">CTX-CAF-0427</div>
          <div class="connector"></div>
          <div class="node">TPL-RESEARCH-V3</div>
          <div class="connector"></div>
          <div class="node">INS-00017</div>
          <div class="connector branch"></div>
          <div class="node-row">
            <div class="node">VAR-A</div>
            <div class="node">VAR-B</div>
            <div class="node">VAR-C</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_audit_log(AUDIT_EVENTS)

