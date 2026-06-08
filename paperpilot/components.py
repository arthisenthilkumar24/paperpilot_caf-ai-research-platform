from datetime import datetime
from html import escape

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from services.search_service import SearchService


SEARCH_CATEGORIES = ["All", "Contexts", "Instructions", "AI Outputs", "Templates", "Audit Logs"]


def render_top_nav() -> None:
    st.markdown(
        """
        <div class="pp-top-nav">
          <div class="top-brand" aria-label="PaperPilot CAF brand">
            <div class="top-brand-mark">
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M3 11.5L21 3.5L16.5 20.5L12 13.5L3 11.5Z" stroke-width="1.8" stroke-linejoin="round"/>
                <path d="M12 13.5L21 3.5" stroke-width="1.8" stroke-linecap="round"/>
              </svg>
            </div>
            <div class="top-brand-copy">
              <strong>PaperPilot_CAF</strong>
              <span>Context Assembly Framework</span>
            </div>
          </div>

          <div class="top-search-shell">
            <span>Search workspace</span>
            <strong>Ctrl + K</strong>
          </div>

          <div class="top-actions" aria-label="Application actions">
            <div class="top-action-primary" role="button" tabindex="0" aria-label="New Context">
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M12 5V19" stroke-width="1.9" stroke-linecap="round"/>
                <path d="M5 12H19" stroke-width="1.9" stroke-linecap="round"/>
              </svg>
              <span>New Context</span>
            </div>
            <div class="top-icon-button" role="button" tabindex="0" aria-label="Notifications">
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M18 9.8C18 6.5 15.4 4 12 4S6 6.5 6 9.8C6 16 3.5 17 3.5 17H20.5C20.5 17 18 16 18 9.8Z" stroke-width="1.7" stroke-linejoin="round"/>
                <path d="M10 20A2.2 2.2 0 0 0 14 20" stroke-width="1.7" stroke-linecap="round"/>
              </svg>
            </div>
            <div class="top-icon-button" role="button" tabindex="0" aria-label="Theme toggle">
              <svg viewBox="0 0 24 24" fill="none" aria-hidden="true">
                <path d="M21 12.8A8.2 8.2 0 1 1 11.2 3C10.6 4.1 10.3 5.4 10.3 6.8A7 7 0 0 0 21 12.8Z" stroke-width="1.7" stroke-linejoin="round"/>
              </svg>
            </div>
            <div class="top-avatar" aria-label="User profile">PP</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_global_search() -> None:
    _ensure_nav_state()
    components.html(
        """
        <script>
        const doc = window.parent.document;
        doc.addEventListener('keydown', function(event) {
          const key = event.key.toLowerCase();
          const input = doc.querySelector('input[aria-label="Global search"]');
          if ((event.ctrlKey || event.metaKey) && key === 'k') {
            event.preventDefault();
            if (input) { input.focus(); }
          }
          if (event.key === 'Escape' && input) {
            input.blur();
          }
        });
        </script>
        """,
        height=0,
    )
    st.markdown("<div class='global-search-card' role='search'>", unsafe_allow_html=True)
    query = st.text_input(
        "Global search",
        value=st.session_state.get("global_search_query", ""),
        placeholder="Search contexts, instructions, versions, outputs, templates, audit logs...",
        key="global_search_query",
        label_visibility="collapsed",
    )
    category = st.radio(
        "Search category",
        SEARCH_CATEGORIES,
        horizontal=True,
        key="global_search_category",
        label_visibility="collapsed",
    )

    if query.strip():
        with st.spinner("Searching workspace index..."):
            service = SearchService()
            try:
                results = service.search_all(query, category=category)
            except Exception as exc:
                st.error(f"Search index unavailable: {exc}")
                results = []
            finally:
                service.close()
        _render_search_results(query, results)
    else:
        _render_search_empty_state()
    st.markdown("</div>", unsafe_allow_html=True)


def _render_search_results(query: str, results: list[dict]) -> None:
    if not results:
        st.markdown(
            "<div class='search-empty'>No matching contexts, prompts, versions, or audit records found.</div>",
            unsafe_allow_html=True,
        )
        _render_recent_searches()
        return

    st.markdown("<div class='search-result-panel'>", unsafe_allow_html=True)
    for index, result in enumerate(results):
        module_type = escape(str(result["module_type"]))
        title = escape(str(result["title"]))
        preview = escape(str(result["preview"]))
        timestamp = escape(_format_timestamp(result.get("timestamp")))
        st.markdown(
            f"""
            <div class="search-result-row">
              <div>
                <span>{module_type}</span>
                <strong>{title}</strong>
                <p>{preview}</p>
              </div>
              <small>{timestamp}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open result", key=f"open_search_{result['result_id']}_{index}", use_container_width=True):
            _select_search_result(query, result)
    st.markdown("</div>", unsafe_allow_html=True)


def _render_search_empty_state() -> None:
    selected = st.session_state.get("selected_search_result")
    if selected:
        title = escape(str(selected["title"]))
        module_type = escape(str(selected["module_type"]))
        preview = escape(str(selected["preview"]))
        st.markdown(
            f"""
            <div class="workspace-indicator">
              <span>Selected Record</span>
              <strong>{module_type} | {title}</strong>
              <p>{preview}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            "<div class='search-empty'>Use global search to locate contexts, instructions, AI outputs, templates, versions, and audit logs.</div>",
            unsafe_allow_html=True,
        )
    _render_recent_searches()


def _render_recent_searches() -> None:
    history = st.session_state.get("search_history", [])
    if not history:
        return
    st.markdown("<div class='recent-searches'><span>Recent searches</span></div>", unsafe_allow_html=True)
    cols = st.columns(min(len(history), 4))
    for col, item in zip(cols, history[:4]):
        with col:
            if st.button(item, key=f"recent_search_{item}", use_container_width=True):
                st.session_state.global_search_query = item
                st.rerun()


def _remember_search(query: str) -> None:
    history = [item for item in st.session_state.get("search_history", []) if item != query]
    st.session_state.search_history = [query, *history][:8]


def _select_search_result(query: str, result: dict) -> None:
    _remember_search(query)
    result_id = str(result.get("result_id", ""))
    artifact_type, _, artifact_id = result_id.partition(":")
    st.session_state.selected_search_result = result
    st.session_state.selected_artifact_id = artifact_id
    st.session_state.selected_artifact_type = artifact_type
    st.session_state.active_page = result["page"]
    st.session_state.nav_overlay_open = False
    st.session_state.sidebar_nav_open = False
    st.rerun()


def _format_timestamp(value: str | None) -> str:
    if not value:
        return "Local artifact"
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return parsed.strftime("%d %b %Y %H:%M")
    except ValueError:
        return str(value)


def _ensure_nav_state() -> None:
    st.session_state.setdefault("nav_overlay_open", False)
    st.session_state.setdefault("sidebar_nav_open", False)
    st.session_state.setdefault("search_history", [])
    st.session_state.setdefault("global_search_query", "")
    st.session_state.setdefault("global_search_category", "All")


def render_navigation_launcher(nav_items: list[str]) -> None:
    _ensure_nav_state()
    left, right = st.columns([0.08, 0.92])
    with left:
        if st.button("☰", key="floating_nav_toggle", help="Open Navigation"):
            st.session_state.nav_overlay_open = not st.session_state.nav_overlay_open
            st.session_state.sidebar_nav_open = st.session_state.nav_overlay_open
            st.rerun()
    with right:
        st.markdown(
            f"""
            <div class="breadcrumb-strip">
              <span>Workspace / PaperPilot_CAF</span>
              <strong>{escape(st.session_state.active_page)}</strong>
            </div>
            """,
            unsafe_allow_html=True,
        )

    if not st.session_state.nav_overlay_open:
        return

    st.markdown("<div class='nav-overlay-panel'>", unsafe_allow_html=True)
    st.markdown("<div class='nav-overlay-title'><span>Navigation</span><strong>Enterprise workflow modules</strong></div>", unsafe_allow_html=True)
    cols = st.columns(3)
    for index, item in enumerate(nav_items):
        with cols[index % 3]:
            button_type = "primary" if st.session_state.active_page == item else "secondary"
            if st.button(item, key=f"overlay_nav_{item}", use_container_width=True, type=button_type):
                st.session_state.active_page = item
                st.session_state.nav_overlay_open = False
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


def render_sidebar(nav_items: list[str]) -> None:
    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand-block">
              <div class="brand-mark">PP</div>
              <h1 class="sidebar-title">PaperPilot_CAF</h1>
              <p class="sidebar-subtitle">Context Assembly Framework</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div class='sidebar-status'>● System deterministic</div>", unsafe_allow_html=True)
        st.markdown(
            f"""
            <div class="sidebar-workspace">
              <span>Current workspace</span>
              <strong>{escape(st.session_state.active_page)}</strong>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Open Navigation", key="sidebar_overlay_toggle", use_container_width=True, help="Open Navigation"):
            st.session_state.nav_overlay_open = True
            st.session_state.sidebar_nav_open = True
            st.rerun()
        for item in nav_items:
            button_type = "primary" if st.session_state.active_page == item else "secondary"
            if st.button(item, key=f"nav_{item}", use_container_width=True, type=button_type):
                st.session_state.active_page = item
                st.rerun()


def page_header(title: str, subtitle: str, meta: str) -> None:
    selected = st.session_state.get("selected_search_result")
    selected_markup = ""
    if selected and selected.get("page") == st.session_state.get("active_page"):
        selected_markup = f"""
        <div class="selected-record-banner">
          <span>Opened from search</span>
          <strong>{escape(str(selected.get("module_type", "")))} | {escape(str(selected.get("title", "")))}</strong>
        </div>
        """
    st.markdown(
        f"""
        <div class="page-header">
          <div>
            <div class="eyebrow">Internal Engineering Platform</div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
          </div>
          <div class="header-meta">
            <span class="status-dot"></span>
            <span>{meta}</span>
          </div>
        </div>
        {selected_markup}
        """,
        unsafe_allow_html=True,
    )


def render_guardrail_strip() -> None:
    items = ["Not an AI model", "No decisions", "No inference", "No optimization", "No ranking"]
    markup = "".join(f"<span>{item}</span>" for item in items)
    st.markdown(f"<div class='guardrail-strip'>{markup}</div>", unsafe_allow_html=True)


def section_label(title: str, caption: str) -> None:
    st.markdown(f"<div class='section-label'><h3>{title}</h3><p>{caption}</p></div>", unsafe_allow_html=True)


def card(title: str, body: str, badge: str | None = None) -> None:
    badge_markup = f"<span class='card-badge'>{badge}</span>" if badge else ""
    st.markdown(
        f"""
        <div class="glass-card">
          <div class="card-top"><h4>{title}</h4>{badge_markup}</div>
          <p>{body}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def metric_card(label: str, value: str, caption: str) -> None:
    st.markdown(
        f"""
        <div class="metric-card">
          <span>{label}</span>
          <strong>{value}</strong>
          <p>{caption}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def pill(label: str) -> None:
    st.markdown(f"<span class='pill'>{label}</span>", unsafe_allow_html=True)


def render_progress(current: int, total: int, label: str) -> None:
    pct = current / total
    st.markdown(f"<div class='progress-label'>{label}: step {current} of {total}</div>", unsafe_allow_html=True)
    st.progress(pct)


def context_editor(context: dict) -> dict:
    edited = {}
    edited["context_id"] = st.text_input("Context ID", context["context_id"])
    edited["task_objective"] = st.text_area("Task objective", context["task_objective"], height=120)
    edited["target_audience"] = st.text_input("Target audience", context["target_audience"])
    edited["tone_style"] = st.text_input("Tone style", context["tone_style"])
    constraints_text = st.text_area("Constraints", "\n".join(context["constraints"]), height=110)
    edited["constraints"] = [item.strip() for item in constraints_text.splitlines() if item.strip()]
    edited["output_structure"] = st.text_area("Output structure", context["output_structure"], height=90)
    edited["risk_level"] = st.selectbox("Risk level", ["Low", "Medium", "High", "Critical"], index=["Low", "Medium", "High", "Critical"].index(context["risk_level"]))
    edited["review_escalation"] = st.text_area("Review escalation", context.get("review_escalation", ""), height=80)
    edited["template_id"] = st.text_input("Template ID", context["template_id"])
    return edited


def diff_table() -> None:
    df = pd.DataFrame(
        [
            {"field": "constraints", "previous": "Human workflow", "current": "Human-controlled workflow"},
            {"field": "variant_policy", "previous": "Unspecified", "current": "No automatic ranking"},
            {"field": "review_policy", "previous": "Optional", "current": "Required before export"},
        ]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)


def timeline_card(version: str, title: str, time: str, description: str, badge: str) -> None:
    st.markdown(
        f"""
        <div class="timeline-card">
          <div class="timeline-dot"></div>
          <div>
            <div class="card-top"><h4>{version} · {title}</h4><span class="card-badge">{badge}</span></div>
            <p>{description}</p>
            <small>{time}</small>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_audit_log(events: list[dict]) -> None:
    section_label("Audit Log", "Recent deterministic events")
    for event in events:
        st.markdown(
            f"""
            <div class="audit-row">
              <span>{event['time']}</span>
              <strong>{event['actor']}</strong>
              <p>{event['action']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
