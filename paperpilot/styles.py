import streamlit as st


def inject_css() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;700&display=swap');

        :root {
          --navy: #07111f;
          --black: #05070b;
          --panel: rgba(255, 255, 255, 0.065);
          --panel-strong: rgba(255, 255, 255, 0.1);
          --line: rgba(148, 163, 184, 0.28);
          --text: #ffffff;
          --secondary: #cbd5e1;
          --muted: #94a3b8;
          --cyan: #7dd3fc;
          --purple: #9f7aea;
          --ok: #4ade80;
          --button-bg: #111827;
          --button-border: #334155;
          --button-primary-a: #2563eb;
          --button-primary-b: #3b82f6;
        }

        html, body, [class*="css"] {
          font-family: Inter, sans-serif;
          color: var(--text);
        }

        .stApp {
          background:
            radial-gradient(circle at 18% 0%, rgba(57, 213, 255, 0.12), transparent 26rem),
            radial-gradient(circle at 86% 8%, rgba(159, 122, 234, 0.11), transparent 28rem),
            linear-gradient(135deg, var(--black), var(--navy) 52%, #0b1020);
          color: var(--text);
        }

        .stApp,
        .stApp p,
        .stApp span,
        .stApp label,
        .stApp div {
          color: inherit;
        }

        h1, h2, h3, h4, h5, h6,
        .stMarkdown h1,
        .stMarkdown h2,
        .stMarkdown h3,
        .stMarkdown h4 {
          color: #ffffff;
          font-weight: 750;
          letter-spacing: 0;
        }

        p,
        label,
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stWidgetLabel"],
        [data-testid="stWidgetLabel"] p {
          color: var(--secondary);
          font-weight: 560;
        }

        small,
        .stCaptionContainer,
        [data-testid="stCaptionContainer"],
        [data-testid="stMarkdownContainer"] small {
          color: var(--muted);
          font-weight: 550;
        }

        [data-testid="stHeader"] {
          background: transparent;
          height: 0;
        }

        [data-testid="stToolbar"] {
          display: none;
        }

        .block-container {
          padding-top: 5.3rem;
          padding-bottom: 4rem;
          max-width: 1500px;
        }

        [data-testid="stSidebar"] {
          background: rgba(2, 8, 18, 0.82);
          border-right: 1px solid var(--line);
          padding-top: 4.75rem;
        }

        [data-testid="stSidebar"] * {
          color: #e5e7eb;
        }

        .pp-top-nav {
          position: fixed;
          top: 0;
          left: 0;
          right: 0;
          z-index: 100000;
          height: 72px;
          display: grid;
          grid-template-columns: minmax(260px, 0.8fr) minmax(280px, 1.05fr) minmax(285px, 0.8fr);
          align-items: center;
          gap: 1rem;
          padding: 0 1.25rem;
          background: linear-gradient(90deg, #06111f, #0d1b2a, #111827);
          border-bottom: 1px solid rgba(57, 213, 255, 0.26);
          box-shadow:
            0 1px 0 rgba(125, 211, 252, 0.18),
            0 14px 38px rgba(0, 0, 0, 0.32),
            0 0 26px rgba(57, 213, 255, 0.08);
          backdrop-filter: blur(18px);
        }

        .pp-top-nav:after {
          content: "";
          position: absolute;
          left: 0;
          right: 0;
          bottom: -1px;
          height: 1px;
          background: linear-gradient(90deg, transparent, rgba(57, 213, 255, 0.72), rgba(96, 165, 250, 0.52), transparent);
          pointer-events: none;
        }

        .top-brand {
          display: flex;
          align-items: center;
          gap: .78rem;
          min-width: 0;
        }

        .top-brand-mark {
          width: 42px;
          height: 42px;
          flex: 0 0 42px;
          border-radius: 8px;
          display: grid;
          place-items: center;
          border: 1px solid rgba(57, 213, 255, 0.48);
          background:
            linear-gradient(145deg, rgba(57, 213, 255, 0.18), rgba(96, 165, 250, 0.08)),
            rgba(255, 255, 255, 0.035);
          box-shadow: inset 0 1px 0 rgba(255, 255, 255, .08), 0 0 22px rgba(57, 213, 255, .12);
        }

        .top-brand-mark svg {
          width: 22px;
          height: 22px;
          stroke: var(--cyan);
          filter: drop-shadow(0 0 7px rgba(57, 213, 255, .45));
        }

        .top-brand-copy {
          min-width: 0;
        }

        .top-brand-copy strong {
          display: block;
          color: #ffffff;
          font-family: "Space Grotesk", sans-serif;
          font-size: 1.04rem;
          line-height: 1.05;
          letter-spacing: 0;
          white-space: nowrap;
        }

        .top-brand-copy span {
          display: block;
          color: #cbd5e1;
          font-size: .78rem;
          font-weight: 600;
          margin-top: .22rem;
          white-space: nowrap;
        }

        .top-search,
        .top-search-shell {
          width: 100%;
          max-width: 650px;
          margin: 0 auto;
          position: relative;
        }

        .top-search-shell {
          height: 42px;
          border-radius: 8px;
          border: 1px solid rgba(190, 221, 255, 0.18);
          background: rgba(255, 255, 255, 0.065);
          color: #cbd5e1;
          display: flex;
          align-items: center;
          justify-content: space-between;
          padding: 0 .9rem;
          box-shadow: inset 0 1px 0 rgba(255, 255, 255, .06), 0 10px 28px rgba(0, 0, 0, .18);
        }

        .top-search-shell span {
          color: #cbd5e1;
          font-weight: 700;
        }

        .top-search-shell strong {
          color: #7dd3fc;
          font-size: .78rem;
          border: 1px solid rgba(125, 211, 252, .22);
          border-radius: 6px;
          padding: .18rem .42rem;
          background: rgba(125, 211, 252, .08);
        }

        .top-search svg {
          position: absolute;
          left: .95rem;
          top: 50%;
          transform: translateY(-50%);
          width: 17px;
          height: 17px;
          stroke: #8fb3c8;
          pointer-events: none;
        }

        .top-search input {
          width: 100%;
          height: 42px;
          border-radius: 8px;
          border: 1px solid rgba(190, 221, 255, 0.18);
          background: rgba(255, 255, 255, 0.065);
          color: #f8fbff;
          padding: 0 .95rem 0 2.65rem;
          outline: none;
          box-shadow: inset 0 1px 0 rgba(255, 255, 255, .06), 0 10px 28px rgba(0, 0, 0, .18);
          transition: border-color .16s ease, box-shadow .16s ease, background .16s ease;
        }

        .top-search input::placeholder {
          color: rgba(202, 213, 226, 0.68);
        }

        .top-search input:focus {
          border-color: rgba(57, 213, 255, 0.62);
          background: rgba(255, 255, 255, 0.085);
          box-shadow: 0 0 0 3px rgba(57, 213, 255, 0.11), 0 14px 34px rgba(0, 0, 0, .24);
        }

        .top-actions {
          display: flex;
          justify-content: flex-end;
          align-items: center;
          gap: .55rem;
          min-width: 0;
        }

        .top-action-primary,
        .top-icon-button,
        .top-avatar {
          border: 1px solid rgba(190, 221, 255, 0.17);
          background: rgba(255, 255, 255, 0.06);
          color: #f8fbff;
          border-radius: 8px;
          transition: transform .16s ease, border-color .16s ease, background .16s ease, box-shadow .16s ease;
          box-shadow: inset 0 1px 0 rgba(255, 255, 255, .06);
        }

        .top-action-primary {
          height: 40px;
          display: inline-flex;
          align-items: center;
          gap: .45rem;
          padding: 0 .78rem;
          font-size: .84rem;
          font-weight: 760;
          white-space: nowrap;
          background: linear-gradient(135deg, rgba(57, 213, 255, 0.2), rgba(96, 165, 250, 0.12));
          border-color: rgba(57, 213, 255, 0.34);
        }

        .top-icon-button,
        .top-avatar {
          width: 40px;
          height: 40px;
          display: grid;
          place-items: center;
          flex: 0 0 40px;
        }

        .top-icon-button svg,
        .top-action-primary svg {
          width: 17px;
          height: 17px;
          stroke: #dff8ff;
        }

        .top-avatar {
          color: var(--cyan);
          font-family: "Space Grotesk", sans-serif;
          font-weight: 800;
          background: rgba(57, 213, 255, 0.105);
          border-color: rgba(57, 213, 255, 0.32);
        }

        .top-action-primary:hover,
        .top-icon-button:hover,
        .top-avatar:hover {
          transform: translateY(-1px);
          border-color: rgba(57, 213, 255, 0.45);
          background: rgba(255, 255, 255, 0.1);
          box-shadow: 0 0 24px rgba(57, 213, 255, .10);
        }

        .global-search-card {
          position: sticky;
          top: 5.1rem;
          z-index: 900;
          border: 1px solid rgba(125, 211, 252, .22);
          background: rgba(2, 8, 18, .72);
          backdrop-filter: blur(18px);
          border-radius: 8px;
          padding: .9rem;
          margin-bottom: .85rem;
          box-shadow: 0 18px 42px rgba(0, 0, 0, .18);
          animation: fadeIn .18s ease both;
        }

        .search-result-panel {
          display: grid;
          gap: .6rem;
          margin-top: .75rem;
          max-height: min(52vh, 620px);
          overflow: auto;
          padding-right: .15rem;
        }

        .search-result-row {
          border: 1px solid rgba(148, 163, 184, .22);
          background: rgba(255, 255, 255, .055);
          border-radius: 8px;
          padding: .85rem;
          display: grid;
          grid-template-columns: 1fr auto;
          gap: 1rem;
          align-items: start;
          transition: border-color .16s ease, background .16s ease, transform .16s ease;
        }

        .search-result-row:hover {
          transform: translateY(-1px);
          border-color: rgba(125, 211, 252, .46);
          background: rgba(255, 255, 255, .08);
        }

        .search-result-row span,
        .recent-searches span,
        .workspace-indicator span,
        .breadcrumb-strip span,
        .sidebar-workspace span {
          color: var(--cyan);
          font-size: .72rem;
          font-weight: 800;
          text-transform: uppercase;
          letter-spacing: .06em;
        }

        .search-result-row strong,
        .workspace-indicator strong,
        .breadcrumb-strip strong,
        .sidebar-workspace strong {
          display: block;
          color: #ffffff;
          font-weight: 800;
          margin: .18rem 0 .25rem;
        }

        .search-result-row p,
        .workspace-indicator p {
          color: var(--secondary);
          margin: 0;
          font-size: .88rem;
        }

        .search-result-row small {
          color: var(--muted);
          font-weight: 650;
          white-space: nowrap;
        }

        .search-empty,
        .workspace-indicator,
        .selected-record-banner,
        .breadcrumb-strip,
        .sidebar-workspace {
          border: 1px solid rgba(148, 163, 184, .2);
          background: rgba(255, 255, 255, .045);
          border-radius: 8px;
          padding: .75rem .9rem;
          color: var(--secondary);
          font-weight: 650;
        }

        .recent-searches {
          margin-top: .75rem;
        }

        .breadcrumb-strip {
          margin-bottom: .75rem;
        }

        .selected-record-banner {
          margin: -.35rem 0 1rem;
          border-color: rgba(125, 211, 252, .32);
          background: rgba(14, 165, 233, .08);
          box-shadow: inset 0 1px 0 rgba(255, 255, 255, .05);
        }

        .selected-record-banner span,
        .nav-overlay-title span {
          color: var(--cyan);
          font-size: .72rem;
          font-weight: 800;
          text-transform: uppercase;
          letter-spacing: .06em;
        }

        .selected-record-banner strong,
        .nav-overlay-title strong {
          display: block;
          color: #ffffff;
          font-weight: 800;
          margin-top: .16rem;
        }

        .sidebar-workspace {
          margin: .7rem 0 .9rem;
        }

        .nav-overlay-panel {
          position: sticky;
          top: 5.5rem;
          z-index: 1000;
          border: 1px solid rgba(125, 211, 252, .24);
          background: rgba(2, 8, 18, .9);
          backdrop-filter: blur(18px);
          border-radius: 8px;
          padding: .85rem;
          margin: -.35rem 0 1rem;
          box-shadow: 0 22px 54px rgba(0, 0, 0, .32);
          animation: navSlide .18s ease both;
        }

        .nav-overlay-title {
          border-bottom: 1px solid rgba(148, 163, 184, .18);
          padding: .15rem .15rem .75rem;
          margin-bottom: .85rem;
        }

        div[data-testid="stButton"] > button[title="Open Navigation"],
        button[title="Open Navigation"] {
          position: sticky;
          top: 5.35rem;
          z-index: 1001;
          min-width: 44px;
          width: 44px;
          height: 44px;
          font-size: 1.2rem;
          border-color: rgba(125, 211, 252, .46) !important;
          box-shadow: 0 0 22px rgba(125, 211, 252, .12) !important;
        }

        div[data-testid="stButton"] > button[title="Open Navigation"]:hover,
        button[title="Open Navigation"]:hover {
          box-shadow: 0 0 0 3px rgba(125, 211, 252, .15), 0 0 28px rgba(125, 211, 252, .22) !important;
        }

        [data-testid="stSidebar"] button,
        div[data-testid="stButton"] > button,
        div[data-testid="stDownloadButton"] > button,
        button[kind],
        .stButton button,
        .stDownloadButton button {
          border-radius: 8px;
          min-height: 2.55rem;
          font-weight: 700;
          letter-spacing: 0;
          color: #ffffff !important;
          background: var(--button-bg) !important;
          border: 1px solid var(--button-border) !important;
          box-shadow: inset 0 1px 0 rgba(255, 255, 255, .06), 0 10px 24px rgba(0, 0, 0, .18);
          transition: transform .16s ease, border-color .16s ease, background .16s ease, box-shadow .16s ease, filter .16s ease;
        }

        [data-testid="stSidebar"] button *,
        div[data-testid="stButton"] > button *,
        div[data-testid="stDownloadButton"] > button *,
        button[kind] *,
        .stButton button *,
        .stDownloadButton button * {
          color: #ffffff !important;
          opacity: 1 !important;
          visibility: visible !important;
        }

        div[data-testid="stButton"] > button[kind="primary"],
        [data-testid="stSidebar"] button[kind="primary"] {
          background: linear-gradient(90deg, var(--button-primary-a), var(--button-primary-b)) !important;
          border-color: rgba(125, 211, 252, .5) !important;
          color: #ffffff !important;
        }

        [data-testid="stSidebar"] button:hover,
        div[data-testid="stButton"] > button:hover,
        div[data-testid="stDownloadButton"] > button:hover,
        button[kind]:hover,
        .stButton button:hover,
        .stDownloadButton button:hover {
          transform: translateY(-1px);
          filter: brightness(1.08);
          border-color: rgba(125, 211, 252, .62) !important;
          box-shadow: 0 0 0 3px rgba(59, 130, 246, .12), 0 14px 30px rgba(0, 0, 0, .26);
        }

        [data-testid="stSidebar"] button:focus,
        div[data-testid="stButton"] > button:focus,
        div[data-testid="stDownloadButton"] > button:focus,
        button[kind]:focus {
          outline: 2px solid rgba(125, 211, 252, .65) !important;
          outline-offset: 2px;
        }

        .brand-mark {
          width: 48px;
          height: 48px;
          border: 1px solid rgba(57, 213, 255, 0.5);
          border-radius: 8px;
          display: grid;
          place-items: center;
          font-family: "Space Grotesk", sans-serif;
          font-weight: 800;
          color: var(--cyan);
          background: linear-gradient(145deg, rgba(57, 213, 255, 0.16), rgba(159, 122, 234, 0.14));
          margin-bottom: .9rem;
        }

        .sidebar-title {
          font-family: "Space Grotesk", sans-serif;
          font-size: 2rem;
          line-height: 1;
          margin: 0;
          color: #ffffff;
          font-weight: 800;
          letter-spacing: .01em;
          text-shadow: 0 0 10px rgba(59, 130, 246, 0.25);
        }

        .sidebar-subtitle {
          color: #cbd5e1;
          font-size: .94rem;
          font-weight: 650;
          letter-spacing: .015em;
          margin: .36rem 0 0;
          text-shadow: 0 0 10px rgba(59, 130, 246, 0.18);
        }

        .sidebar-brand-block {
          padding: .15rem 0 1rem;
          margin-bottom: .25rem;
        }

        .sidebar-status, .save-state, .validation-ok {
          color: var(--ok);
          font-size: .82rem;
          font-weight: 700;
          margin: .8rem 0 1rem;
        }

        .validation-warn {
          color: #ffd38a;
          font-size: .82rem;
          font-weight: 700;
          margin: .8rem 0;
        }

        .floating-save {
          position: sticky;
          bottom: 1rem;
          z-index: 5;
          width: fit-content;
          margin-left: auto;
          border: 1px solid rgba(126, 231, 182, .28);
          background: rgba(7, 17, 31, .9);
          color: var(--ok);
          border-radius: 8px;
          padding: .55rem .75rem;
          box-shadow: 0 18px 42px rgba(0, 0, 0, .25);
          backdrop-filter: blur(18px);
        }

        .page-header {
          display: flex;
          justify-content: space-between;
          gap: 1.5rem;
          align-items: flex-start;
          padding: 1.2rem 1.35rem;
          border: 1px solid var(--line);
          background: rgba(255, 255, 255, 0.055);
          backdrop-filter: blur(18px);
          border-radius: 8px;
          margin-bottom: 1rem;
        }

        .eyebrow {
          color: var(--cyan);
          font-weight: 800;
          text-transform: uppercase;
          font-size: .72rem;
          letter-spacing: .08em;
        }

        .page-header h1 {
          font-family: "Space Grotesk", sans-serif;
          font-size: clamp(2rem, 5vw, 4.2rem);
          line-height: 1;
          margin: .3rem 0 .5rem;
          letter-spacing: 0;
        }

        .page-header p, .glass-card p, .metric-card p, .section-label p {
          color: var(--secondary);
          margin: 0;
          font-weight: 550;
        }

        .header-meta {
          min-width: 245px;
          display: flex;
          gap: .6rem;
          align-items: center;
          justify-content: flex-end;
          color: var(--secondary);
          font-size: .9rem;
          font-weight: 650;
        }

        .status-dot {
          width: 10px;
          height: 10px;
          border-radius: 50%;
          background: var(--ok);
          box-shadow: 0 0 18px rgba(126, 231, 182, .65);
        }

        .guardrail-strip {
          display: flex;
          flex-wrap: wrap;
          gap: .55rem;
          margin: .8rem 0 1.25rem;
        }

        .guardrail-strip span, .pill, .card-badge {
          border: 1px solid rgba(57, 213, 255, .24);
          color: #dff8ff;
          background: rgba(57, 213, 255, .09);
          border-radius: 999px;
          padding: .34rem .62rem;
          font-size: .74rem;
          font-weight: 750;
        }

        .glass-card, .metric-card, .glass-panel, .timeline-card, .audit-row {
          border: 1px solid var(--line);
          background: var(--panel);
          backdrop-filter: blur(16px);
          border-radius: 8px;
          box-shadow: 0 18px 42px rgba(0, 0, 0, .18);
        }

        .glass-card {
          padding: 1rem;
          min-height: 132px;
          margin-bottom: .85rem;
          transition: transform .16s ease, border-color .16s ease, background .16s ease;
        }

        .glass-card:hover {
          transform: translateY(-2px);
          border-color: rgba(57, 213, 255, .42);
          background: var(--panel-strong);
        }

        .card-top {
          display: flex;
          align-items: flex-start;
          justify-content: space-between;
          gap: .6rem;
        }

        .card-top h4 {
          margin: 0 0 .55rem;
          font-size: 1rem;
          letter-spacing: 0;
          color: #ffffff;
          font-weight: 760;
        }

        .metric-card {
          padding: .95rem;
          min-height: 116px;
        }

        .metric-card span {
          color: var(--muted);
          font-size: .76rem;
          font-weight: 700;
          text-transform: uppercase;
        }

        .metric-card strong {
          display: block;
          font-family: "Space Grotesk", sans-serif;
          font-size: 1.85rem;
          margin: .2rem 0;
          color: white;
        }

        .section-label {
          margin: 1.15rem 0 .75rem;
        }

        .section-label h3 {
          font-family: "Space Grotesk", sans-serif;
          margin: 0;
          font-size: 1.12rem;
          color: #ffffff;
          font-weight: 760;
        }

        .state-panel {
          padding: 1rem;
        }

        .state-row, .field-row {
          display: flex;
          justify-content: space-between;
          gap: 1rem;
          padding: .72rem 0;
          border-bottom: 1px solid var(--line);
        }

        .field-row {
          align-items: flex-start;
          font-size: .86rem;
        }

        .field-row span, .state-row span {
          color: var(--muted);
          font-weight: 650;
        }

        .field-row strong {
          max-width: 58%;
          text-align: right;
          overflow-wrap: anywhere;
          color: #ffffff;
          font-weight: 700;
        }

        .timeline-card {
          position: relative;
          padding: 1rem 1rem 1rem 2.4rem;
          margin-bottom: .85rem;
        }

        .timeline-card:before {
          content: "";
          position: absolute;
          left: 1.03rem;
          top: 2rem;
          bottom: -1rem;
          width: 1px;
          background: rgba(57, 213, 255, .24);
        }

        .timeline-dot {
          position: absolute;
          left: .74rem;
          top: 1.1rem;
          width: .65rem;
          height: .65rem;
          border-radius: 50%;
          background: var(--cyan);
        }

        .audit-row {
          display: grid;
          grid-template-columns: 64px 140px 1fr;
          gap: .75rem;
          align-items: center;
          padding: .75rem .9rem;
          margin-bottom: .55rem;
        }

        .audit-row span, .audit-row p {
          color: var(--secondary);
          margin: 0;
          font-weight: 550;
        }

        .audit-row strong {
          color: #ffffff;
        }

        .lineage {
          border: 1px solid var(--line);
          border-radius: 8px;
          padding: 1.3rem;
          background: rgba(255,255,255,.045);
          margin: 1rem 0;
          display: grid;
          justify-items: center;
        }

        .lineage.compact {
          margin-top: 1rem;
          padding: 1rem;
        }

        .node-row {
          display: flex;
          gap: .8rem;
          flex-wrap: wrap;
          justify-content: center;
        }

        .node {
          border: 1px solid rgba(159, 122, 234, .48);
          background: rgba(159, 122, 234, .12);
          border-radius: 8px;
          padding: .75rem 1rem;
          font-weight: 800;
        }

        .node.root {
          border-color: rgba(57, 213, 255, .52);
          background: rgba(57, 213, 255, .12);
        }

        .connector {
          width: 1px;
          height: 30px;
          background: rgba(190, 221, 255, .32);
        }

        .branch {
          width: min(360px, 80%);
          height: 1px;
          margin-bottom: 1rem;
        }

        .spacer-md { height: .75rem; }
        .spacer-lg { height: 1.2rem; }

        textarea,
        input,
        [data-baseweb="input"] input,
        [data-baseweb="textarea"] textarea,
        [data-baseweb="select"],
        [data-baseweb="select"] > div {
          border-radius: 8px !important;
          color: #ffffff !important;
          background: rgba(15, 23, 42, .92) !important;
          border-color: #334155 !important;
          caret-color: var(--cyan);
        }

        textarea::placeholder,
        input::placeholder,
        [data-baseweb="input"] input::placeholder,
        [data-baseweb="textarea"] textarea::placeholder {
          color: #94a3b8 !important;
          opacity: 1 !important;
        }

        textarea:focus,
        input:focus,
        [data-baseweb="input"] input:focus,
        [data-baseweb="textarea"] textarea:focus {
          border-color: rgba(125, 211, 252, .68) !important;
          box-shadow: 0 0 0 3px rgba(125, 211, 252, .13) !important;
          outline: none !important;
        }

        [data-baseweb="select"] span,
        [data-baseweb="select"] div,
        [data-baseweb="popover"] li,
        [role="option"] {
          color: #ffffff !important;
          font-weight: 560;
        }

        [data-baseweb="popover"] ul {
          background: #0f172a !important;
          border: 1px solid #334155 !important;
        }

        [data-baseweb="popover"] li:hover,
        [role="option"]:hover {
          background: rgba(59, 130, 246, .18) !important;
          color: #ffffff !important;
        }

        [data-testid="stRadio"] label,
        [data-testid="stCheckbox"] label,
        [data-testid="stMultiSelect"] label,
        [data-testid="stSelectbox"] label,
        [data-testid="stTextInput"] label,
        [data-testid="stTextArea"] label,
        [data-testid="stSlider"] label {
          color: #e5e7eb !important;
          font-weight: 650 !important;
        }

        [data-testid="stSlider"] [data-testid="stTickBar"] *,
        [data-testid="stSlider"] [data-testid="stThumbValue"] {
          color: #ffffff !important;
        }

        .stCodeBlock,
        pre,
        code {
          color: #e5e7eb !important;
          background: rgba(2, 8, 18, .72) !important;
        }

        @keyframes fadeIn {
          from { opacity: 0; transform: translateY(-4px); }
          to { opacity: 1; transform: translateY(0); }
        }

        @keyframes navSlide {
          from { opacity: 0; transform: translateY(-8px); }
          to { opacity: 1; transform: translateY(0); }
        }

        [data-testid="stDataFrame"] * {
          color: #e5e7eb !important;
        }

        [data-testid="stDataFrame"] {
          border: 1px solid var(--line);
          border-radius: 8px;
          overflow: hidden;
        }

        .prompt-meta-panel {
          padding: .9rem;
          display: grid;
          gap: .7rem;
        }

        .prompt-meta-panel div {
          display: grid;
          gap: .25rem;
          padding-bottom: .65rem;
          border-bottom: 1px solid rgba(148, 163, 184, .18);
        }

        .prompt-meta-panel div:last-child {
          border-bottom: 0;
          padding-bottom: 0;
        }

        .prompt-meta-panel span {
          color: var(--muted);
          font-size: .73rem;
          font-weight: 760;
          text-transform: uppercase;
        }

        .prompt-meta-panel strong {
          color: #ffffff;
          font-size: .88rem;
          font-weight: 650;
          line-height: 1.35;
          overflow-wrap: anywhere;
        }

        [data-testid="stTextArea"] textarea {
          font-family: "Cascadia Code", "JetBrains Mono", Consolas, monospace;
          line-height: 1.48;
          font-size: .9rem;
          background:
            linear-gradient(180deg, rgba(15, 23, 42, .95), rgba(2, 8, 18, .94)) !important;
          border: 1px solid rgba(125, 211, 252, .22) !important;
        }

        [data-testid="stAlert"] {
          border-radius: 8px;
          border: 1px solid rgba(148, 163, 184, .24);
          background: rgba(15, 23, 42, .82);
        }

        [data-testid="stAlert"] * {
          color: #ffffff !important;
          font-weight: 560;
        }

        @media (max-width: 900px) {
          .block-container {
            padding-top: 8rem;
          }
          [data-testid="stSidebar"] {
            padding-top: 7.2rem;
          }
          .global-search-card {
            top: 7.45rem;
          }
          .pp-top-nav {
            height: auto;
            min-height: 116px;
            grid-template-columns: 1fr auto;
            grid-template-areas:
              "brand actions"
              "search search";
            gap: .7rem;
            padding: .75rem .85rem;
          }
          .top-brand {
            grid-area: brand;
          }
          .top-search,
          .top-search-shell {
            grid-area: search;
            max-width: none;
          }
          .search-result-row {
            grid-template-columns: 1fr;
          }
          .top-actions {
            grid-area: actions;
          }
          div[data-testid="stButton"] > button[title="Open Navigation"],
          button[title="Open Navigation"] {
            top: 7.65rem;
          }
          .top-action-primary span {
            display: none;
          }
          .page-header {
            flex-direction: column;
          }
          .header-meta {
            justify-content: flex-start;
            min-width: 0;
          }
          .audit-row {
            grid-template-columns: 1fr;
          }
        }

        @media (max-width: 560px) {
          .block-container {
            padding-top: 10.5rem;
          }
          .pp-top-nav {
            grid-template-columns: 1fr;
            grid-template-areas:
              "brand"
              "search"
              "actions";
          }
          .top-actions {
            justify-content: flex-start;
          }
          .global-search-card {
            top: 10.9rem;
          }
          div[data-testid="stButton"] > button[title="Open Navigation"],
          button[title="Open Navigation"] {
            top: 11rem;
          }
          .top-brand-copy strong {
            font-size: .96rem;
          }
          .top-brand-copy span {
            font-size: .72rem;
          }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
