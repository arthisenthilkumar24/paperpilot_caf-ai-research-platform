import streamlit as st

from database.db import init_db
from database.seed import seed_database
from paperpilot.data import DEFAULT_CONTEXT
from paperpilot.state import ensure_state
from paperpilot.styles import inject_css
from paperpilot.components import (
    render_global_search,
    render_navigation_launcher,
    render_sidebar,
    render_top_nav,
)

from ui.assembly_page import render_instruction_assembly
from ui.audit_page import render_audit_trail
from ui.context_page import render_context_builder
from ui.dashboard import render_dashboard
from ui.feedback_page import render_feedback
from ui.prompt_studio import render_prompt_studio
from ui.question_page import render_question_engine
from ui.research_page import render_ai_research_generator
from ui.settings_page import render_settings
from ui.variants_page import render_variants
from ui.version_page import render_version_control


# =====================================================
# NAVIGATION
# =====================================================

NAV_ITEMS = [
    "Dashboard",
    "Question Engine",
    "Context Builder",
    "Instruction Assembly",
    "Prompt Studio",
    "AI Research Generator",
    "Version Control",
    "Variants",
    "Feedback Signals",
    "Audit Trail",
    "Settings",
]

PAGES = {
    "Dashboard": render_dashboard,
    "Question Engine": render_question_engine,
    "Context Builder": render_context_builder,
    "Instruction Assembly": render_instruction_assembly,
    "Prompt Studio": render_prompt_studio,
    "AI Research Generator": render_ai_research_generator,
    "Version Control": render_version_control,
    "Variants": render_variants,
    "Feedback Signals": render_feedback,
    "Audit Trail": render_audit_trail,
    "Settings": render_settings,
}


# =====================================================
# GLOBAL STYLE FIXES
# =====================================================

def inject_global_fix_styles() -> None:

    st.markdown(
        """
        <style>

        /* =====================================================
           GLOBAL BACKGROUND
        ===================================================== */

        .stApp {
            background:
                linear-gradient(
                    90deg,
                    #020617 0%,
                    #06111f 40%,
                    #111827 100%
                );

            color: #f8fafc;
        }

        /* =====================================================
           GLOBAL TEXT
        ===================================================== */

        body,
        p,
        label,
        li {
            color: #f8fafc !important;
        }

        h1, h2, h3, h4, h5, h6 {
            color: #ffffff !important;
            font-weight: 700 !important;
        }

        /* =====================================================
           INPUT FIELDS
        ===================================================== */

        .stTextInput input,
        .stTextArea textarea,
        textarea,
        input {

            background: #0f172a !important;

            color: #ffffff !important;

            border: 1px solid #475569 !important;

            border-radius: 14px !important;

            font-weight: 600 !important;

            padding: 12px !important;

            caret-color: #ffffff !important;
        }

        /* =====================================================
           INPUT PLACEHOLDER
        ===================================================== */

        .stTextInput input::placeholder,
        .stTextArea textarea::placeholder,
        textarea::placeholder,
        input::placeholder {

            color: #cbd5e1 !important;

            opacity: 1 !important;
        }

        /* =====================================================
           SELECTBOX
        ===================================================== */

        .stSelectbox * {
            color: #ffffff !important;
        }

        /* =====================================================
           BUTTONS
        ===================================================== */

        .stButton button {

            background:
                linear-gradient(
                    90deg,
                    #2563eb,
                    #3b82f6
                ) !important;

            color: #ffffff !important;

            border: 1px solid #60a5fa !important;

            border-radius: 12px !important;

            font-weight: 700 !important;

            transition: all 0.3s ease !important;
        }

        .stButton button:hover {

            background:
                linear-gradient(
                    90deg,
                    #1d4ed8,
                    #2563eb
                ) !important;

            color: #ffffff !important;

            transform: translateY(-1px);

            box-shadow:
                0 0 20px rgba(59,130,246,0.35);
        }

        /* =====================================================
           SIDEBAR
        ===================================================== */

        section[data-testid="stSidebar"] {

            background:
                linear-gradient(
                    180deg,
                    #020617 0%,
                    #06111f 100%
                ) !important;

            border-right: 1px solid #1e293b;
        }

        section[data-testid="stSidebar"] * {
            color: #ffffff !important;
        }

        /* =====================================================
           EXPANDER HEADER FIX
        ===================================================== */

        .streamlit-expanderHeader {

            background: #e5e7eb !important;

            color: #000000 !important;

            font-weight: 700 !important;

            border-radius: 10px !important;
        }

        .streamlit-expanderHeader p,
        .streamlit-expanderHeader span,
        .streamlit-expanderHeader div {

            color: #000000 !important;
        }

        .streamlit-expanderHeader:hover {

            background: #d1d5db !important;
        }

        /* =====================================================
           SEARCH BAR
        ===================================================== */

        .stTextInput input:focus,
        .stTextArea textarea:focus {

            border: 1px solid #3b82f6 !important;

            box-shadow:
                0 0 0 1px #3b82f6,
                0 0 20px rgba(59,130,246,0.25) !important;
        }

        /* =====================================================
           BLOCK CONTAINER
        ===================================================== */

        .block-container {
            padding-top: 6rem !important;
        }

        /* =====================================================
           CODE BLOCKS
        ===================================================== */

        code {
            color: #7dd3fc !important;
        }

        pre {

            background: #020617 !important;

            border: 1px solid #1e293b !important;

            border-radius: 14px !important;
        }

        /* =====================================================
           SCROLLBAR
        ===================================================== */

        ::-webkit-scrollbar {
            width: 10px;
        }

        ::-webkit-scrollbar-track {
            background: #0f172a;
        }

        ::-webkit-scrollbar-thumb {

            background: #334155;

            border-radius: 12px;
        }

        ::-webkit-scrollbar-thumb:hover {
            background: #475569;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )


# =====================================================
# MAIN APP
# =====================================================

def main() -> None:

    init_db()
    seed_database()

    st.set_page_config(
        page_title="PaperPilot_CAF",
        page_icon="PP",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Existing styles
    inject_css()

    # Global visibility fixes
    inject_global_fix_styles()

    # Session state
    ensure_state(DEFAULT_CONTEXT)

    # Layout components
    render_top_nav()
    render_sidebar(NAV_ITEMS)
    render_global_search()
    render_navigation_launcher(NAV_ITEMS)

    # Current page
    current_page = st.session_state.get(
        "active_page",
        "Dashboard"
    )

    if current_page not in PAGES:
        current_page = "Dashboard"

    # Render page
    PAGES[current_page]()


# =====================================================
# RUN APP
# =====================================================

if __name__ == "__main__":
    main()
