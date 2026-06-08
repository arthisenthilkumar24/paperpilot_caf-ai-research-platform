import copy

import streamlit as st


def ensure_state(default_context: dict) -> None:
    if "active_page" not in st.session_state:
        st.session_state.active_page = "Dashboard"
    if "context" not in st.session_state:
        st.session_state.context = copy.deepcopy(default_context)
    if "questions" not in st.session_state:
        st.session_state.questions = {
            "task_objective": default_context["task_objective"],
            "target_audience": default_context["target_audience"],
            "tone_style": default_context["tone_style"],
            "constraints": default_context["constraints"],
            "output_structure": default_context["output_structure"],
            "risk_level": default_context["risk_level"],
            "review_escalation": default_context.get("review_escalation", ""),
        }
    if "change_count" not in st.session_state:
        st.session_state.change_count = 0
    if "regen_count" not in st.session_state:
        st.session_state.regen_count = 2
    if "save_status" not in st.session_state:
        st.session_state.save_status = "No unsaved changes"
    st.session_state.setdefault("sidebar_nav_open", False)
    st.session_state.setdefault("nav_overlay_open", False)
    st.session_state.setdefault("search_history", [])
    st.session_state.setdefault("global_search_query", "")
    st.session_state.setdefault("global_search_category", "All")
    st.session_state.setdefault("selected_search_result", None)
    st.session_state.setdefault("selected_artifact_id", None)
    st.session_state.setdefault("selected_artifact_type", None)


def update_context_from_questions() -> None:
    questions = st.session_state.questions
    st.session_state.context.update(
        {
            "task_objective": questions.get("task_objective", ""),
            "target_audience": questions.get("target_audience", ""),
            "tone_style": questions.get("tone_style", ""),
            "constraints": questions.get("constraints", []),
            "output_structure": questions.get("output_structure", ""),
            "risk_level": questions.get("risk_level", ""),
            "review_escalation": questions.get("review_escalation", ""),
        }
    )
    st.session_state.change_count += 1
