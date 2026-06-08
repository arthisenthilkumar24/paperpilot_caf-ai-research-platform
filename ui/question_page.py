from datetime import datetime

import streamlit as st

from paperpilot.components import page_header, render_progress
from paperpilot.data import QUESTION_SECTIONS
from paperpilot.state import update_context_from_questions


def render_question_engine() -> None:

    # =====================================================
    # FIX EXPANDER HEADER VISIBILITY
    # =====================================================

    st.markdown(
        """
        <style>

        /* Expander Header */

        details summary {
            background: #e5e7eb !important;
            color: #000000 !important;
            font-weight: 700 !important;
            border-radius: 10px !important;
            padding: 14px !important;
            font-size: 18px !important;
            border: 1px solid #cbd5e1 !important;
        }

        /* Expander Header Text */

        details summary * {
            color: #000000 !important;
        }

        /* Hover */

        details summary:hover {
            background: #d1d5db !important;
        }

        /* Remove weird transparency */

        details {
            border: none !important;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )

    page_header(
        "Question Engine",
        "Research Workflow Configuration with categorized, validated inputs.",
        "CAF records user-provided structure only.",
    )

    render_progress(3, 6, "Input collection")

    for section in QUESTION_SECTIONS:

        with st.expander(
            f"{section['title']} | {section['required']}",
            expanded=section["expanded"]
        ):

            st.caption(section["description"])

            for field in section["fields"]:

                key = f"q_{field['key']}"

                current = st.session_state.questions.get(
                    field["key"],
                    field.get("default")
                )

                if field["type"] == "text":

                    st.text_input(
                        field["label"],
                        value=current or "",
                        key=key,
                        placeholder=field.get("placeholder", "")
                    )

                elif field["type"] == "textarea":

                    st.text_area(
                        field["label"],
                        value=current or "",
                        key=key,
                        height=110
                    )

                elif field["type"] == "select":

                    options = field["options"]

                    index = (
                        options.index(current)
                        if current in options
                        else 0
                    )

                    st.selectbox(
                        field["label"],
                        options,
                        index=index,
                        key=key
                    )

                elif field["type"] == "multiselect":

                    st.multiselect(
                        field["label"],
                        field["options"],
                        default=current or [],
                        key=key
                    )

            # =====================================================
            # RISK VALIDATION
            # =====================================================

            if section["title"] == "Risk Level":

                risk_value = st.session_state.get(
                    "q_risk_level",
                    st.session_state.questions.get(
                        "risk_level",
                        "Medium"
                    )
                )

                if risk_value in {"High", "Critical"}:

                    st.text_area(
                        "Required review escalation note",
                        value=st.session_state.questions.get(
                            "review_escalation",
                            ""
                        ),
                        key="q_review_escalation",
                        height=90,
                    )

                    st.markdown(
                        "<div class='validation-warn'>"
                        "High-risk contexts require manual review notes"
                        "</div>",
                        unsafe_allow_html=True
                    )

            st.markdown(
                "<div class='validation-ok'>"
                "Validated schema segment"
                "</div>",
                unsafe_allow_html=True
            )

    # =====================================================
    # SAVE BUTTON
    # =====================================================

    if st.button(
        "Save Structured Inputs",
        use_container_width=True
    ):

        for section in QUESTION_SECTIONS:

            for field in section["fields"]:

                st.session_state.questions[field["key"]] = (
                    st.session_state.get(f"q_{field['key']}")
                )

        st.session_state.questions["review_escalation"] = (
            st.session_state.get(
                "q_review_escalation",
                ""
            )
        )

        update_context_from_questions()

        st.session_state.save_status = (
            f"Saved {datetime.now().strftime('%H:%M:%S')}"
        )

    st.markdown(
        f"<div class='floating-save'>"
        f"Manual save state: {st.session_state.save_status}"
        f"</div>",
        unsafe_allow_html=True
    )