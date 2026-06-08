import streamlit as st

from paperpilot.components import diff_table, page_header, section_label, timeline_card
from paperpilot.data import VERSIONS


def render_version_control() -> None:
    page_header(
        "Version Control",
        "Git-like immutable history for instruction artifacts.",
        "Rollback is manual and auditable.",
    )
    left, right = st.columns([0.95, 1.05])
    with left:
        section_label("Version Timeline", "Recorded changes")
        for version in VERSIONS:
            with st.expander(f"{version['id']} | {version['title']}", expanded=version["id"] == "v1.4.2"):
                timeline_card(version["id"], version["title"], version["time"], version["description"], version["badge"])
                st.caption("Immutable record. Rollback creates a new version rather than mutating history.")
    with right:
        section_label("Diff Comparison", "Selected version delta")
        diff_table()
        st.button("Rollback Selected Version", use_container_width=True)
        st.caption("Rollback creates a new version entry; history remains immutable.")
