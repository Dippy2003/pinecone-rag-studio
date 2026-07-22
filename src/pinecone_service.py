"""Small Pinecone client helpers used by the application."""

from __future__ import annotations

from typing import Any

from pinecone import Pinecone

from src.config import AppConfig


def create_index_client(config: AppConfig) -> Any:
    """Create a client for the configured index without logging credentials."""

    if not config.pinecone_api_key:
        raise ValueError(
            "Pinecone is not configured. Add PINECONE_API_KEY to .env or "
            "Streamlit secrets."
        )

    client = Pinecone(api_key=config.pinecone_api_key)
    return client.Index(config.index_name)
