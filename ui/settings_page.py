import streamlit as st

from paperpilot.components import page_header, render_guardrail_strip


def render_settings() -> None:
    page_header("Settings", "Workspace preferences and system constraints.", "Configuration dashboard")
    render_guardrail_strip()
    st.toggle("Require human review before export", value=True)
    st.toggle("Allow automatic variant ranking", value=False, disabled=True)
    st.toggle("Allow autonomous optimization", value=False, disabled=True)
    st.selectbox("Default template", ["Research Brief v3", "Implementation Plan v2", "Audit Summary v1"])
    st.selectbox("Theme density", ["Comfortable", "Compact", "Expanded"])

