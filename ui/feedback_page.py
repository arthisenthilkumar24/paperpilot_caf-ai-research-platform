import pandas as pd
import streamlit as st

from paperpilot.components import metric_card, page_header
from paperpilot.data import FEEDBACK_TAGS


def render_feedback() -> None:
    page_header(
        "Feedback Signals",
        "Human evaluation capture and workflow telemetry.",
        "Signals are observed, not converted into automatic decisions.",
    )
    cols = st.columns(4)
    with cols[0]:
        rating = st.slider("Human rating", 1, 5, 4)
        metric_card("Rating", f"{rating}/5", "Manual signal")
    with cols[1]:
        metric_card("Regenerations", str(st.session_state.regen_count), "Session count")
    with cols[2]:
        metric_card("Manual Edits", str(st.session_state.change_count), "Context changes")
    with cols[3]:
        metric_card("Completion", "18m", "Tracked duration")

    selected = st.multiselect("Feedback tags", FEEDBACK_TAGS, default=["Needs tighter constraints", "Ready for review"])
    st.progress(rating / 5)
    st.dataframe(
        pd.DataFrame(
            [
                {"signal": "rating", "value": rating, "source": "human"},
                {"signal": "tags", "value": ", ".join(selected), "source": "human"},
                {"signal": "manual_edits", "value": st.session_state.change_count, "source": "system log"},
                {"signal": "regeneration_count", "value": st.session_state.regen_count, "source": "system log"},
            ]
        ),
        use_container_width=True,
        hide_index=True,
    )

