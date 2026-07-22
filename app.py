"""Streamlit entry point for Pinecone RAG Studio."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import streamlit as st

from src.config import AppConfig, load_config
from src.pinecone_service import create_index_client
from src.retrieval_service import search_notes
from src.ui_helpers import render_debug_error, render_search_result


st.set_page_config(
    page_title="Pinecone RAG Studio",
    page_icon="📚",
    layout="wide",
)

DEFAULT_MODULES = [
    "All modules",
    "Data Analytics",
    "Software Quality",
    "Computer Architecture",
    "Other uploaded module",
]


def _streamlit_secrets() -> Mapping[str, Any]:
    try:
        # Converting inside the try block forces Streamlit's lazy secrets proxy
        # to parse here, where a missing secrets file can be handled safely.
        return dict(st.secrets)
    except Exception:
        return {}


@st.cache_resource
def _load_index(config: AppConfig) -> Any:
    return create_index_client(config)


config = load_config(_streamlit_secrets())

st.title("📚 Pinecone RAG Studio")
st.write("Search your university lecture notes using meaning and metadata.")

with st.sidebar:
    st.header("Search settings")
    module_option = st.selectbox("Selected module", DEFAULT_MODULES)
    custom_module = ""
    if module_option == "Other uploaded module":
        custom_module = st.text_input("Module name")

    show_debug = st.toggle("Show technical details", value=False)
    st.divider()
    st.caption(f"Index: {config.index_name}")
    st.caption(f"Namespace: {config.namespace}")
    if config.pinecone_api_key:
        st.success("Pinecone is configured")
    else:
        st.error("Pinecone API key is missing")

selected_module = None
if module_option == "Other uploaded module":
    selected_module = custom_module.strip() or None
elif module_option != "All modules":
    selected_module = module_option

st.subheader("🔎 Search Notes")
with st.form("search_notes_form"):
    question = st.text_input(
        "Ask a question",
        placeholder="Example: What happens when the next instruction is unknown?",
    )
    search_submitted = st.form_submit_button("Search notes")

if search_submitted:
    if module_option == "Other uploaded module" and not selected_module:
        st.warning("Enter the uploaded module name you want to search.")
    elif not config.pinecone_api_key:
        st.error(
            "Add PINECONE_API_KEY to your .env file or Streamlit secrets "
            "before searching."
        )
    else:
        try:
            with st.spinner("Searching your lecture notes..."):
                results = search_notes(
                    index=_load_index(config),
                    namespace=config.namespace,
                    text_field=config.text_field,
                    question=question,
                    module=selected_module,
                    top_k=5,
                )

            if not results:
                module_message = (
                    f" in {selected_module}" if selected_module else ""
                )
                st.info(f"No matching notes were found{module_message}.")
            else:
                st.subheader("Most relevant notes")
                for number, result in enumerate(results, start=1):
                    render_search_result(result, number)
        except ValueError as error:
            st.warning(str(error))
        except Exception as error:
            st.error(
                "Search could not be completed. Check the Pinecone settings "
                "and try again."
            )
            render_debug_error(error, show_debug)
