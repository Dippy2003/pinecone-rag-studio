"""Reusable Streamlit rendering helpers."""

from __future__ import annotations

import streamlit as st

from src.models import SearchResult


def render_search_result(result: SearchResult, number: int) -> None:
    """Render one search result with all available source metadata."""

    with st.container(border=True):
        st.markdown(f"### {number}. {result.topic}")
        st.write(result.text)

        details = [f"Module: {result.module}"]
        if result.filename:
            details.append(f"File: {result.filename}")
        if result.page_number is not None:
            details.append(f"Page: {result.page_number}")
        details.append(f"Score: {result.score:.4f}")
        st.caption(" | ".join(details))


def render_debug_error(error: Exception, enabled: bool) -> None:
    """Keep technical details hidden unless the learner enables debugging."""

    if enabled:
        with st.expander("Technical details"):
            st.code(f"{type(error).__name__}: {error}")
