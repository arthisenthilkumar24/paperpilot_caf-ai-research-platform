import streamlit as st

from paperpilot.components import card, page_header, section_label
from paperpilot.data import VARIANTS


def render_variants() -> None:
    page_header(
        "Variant Management",
        "Structural alternatives with parent-child lineage.",
        "CAF displays variants without ranking or recommendations.",
    )
    cols = st.columns(4)
    for col, variant in zip(cols, VARIANTS):
        with col:
            card(variant["name"], variant["description"], badge=variant["status"])
            st.caption(f"Parent: {variant['parent']}")
    selected_variant = st.radio(
        "Manual variant selection",
        [variant["name"] for variant in VARIANTS],
        horizontal=True,
        help="CAF does not rank or recommend variants. Selection is performed by the reviewer.",
    )
    st.markdown(f"<div class='save-state'>Selected for review: {selected_variant} | Ranking policy: disabled</div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div class="lineage compact">
          <div class="node root">Base</div>
          <div class="connector"></div>
          <div class="node-row">
            <div class="node">Variant A</div>
            <div class="node">Variant B</div>
          </div>
          <div class="connector"></div>
          <div class="node">Variant C</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns(2)
    with left:
        section_label("Variant A", "Template emphasis")
        st.code(VARIANTS[1]["structure"], language="text")
    with right:
        section_label("Variant B", "Template emphasis")
        st.code(VARIANTS[2]["structure"], language="text")
