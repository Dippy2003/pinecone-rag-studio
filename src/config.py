"""Application configuration loaded without exposing secret values."""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any, Mapping

from dotenv import load_dotenv


DEFAULT_INDEX_NAME = "study-notes-search"
DEFAULT_NAMESPACE = "university-notes"
DEFAULT_TEXT_FIELD = "chunk_text"


@dataclass(frozen=True)
class AppConfig:
    """Configuration shared by the Streamlit UI and backend services."""

    pinecone_api_key: str | None
    index_name: str = DEFAULT_INDEX_NAME
    namespace: str = DEFAULT_NAMESPACE
    text_field: str = DEFAULT_TEXT_FIELD


def _read_setting(
    name: str,
    secrets: Mapping[str, Any] | None,
    default: str | None = None,
) -> str | None:
    """Read environment first, then Streamlit secrets, then a safe default."""

    environment_value = os.getenv(name)
    if environment_value:
        return environment_value.strip()

    if secrets is not None:
        try:
            secret_value = secrets.get(name)
        except Exception:
            # Streamlit's secrets proxy raises when no secrets file exists.
            secret_value = None
        if secret_value:
            return str(secret_value).strip()

    return default


def load_config(secrets: Mapping[str, Any] | None = None) -> AppConfig:
    """Load application configuration from local environment sources."""

    load_dotenv()
    return AppConfig(
        pinecone_api_key=_read_setting("PINECONE_API_KEY", secrets),
        index_name=_read_setting(
            "PINECONE_INDEX_NAME", secrets, DEFAULT_INDEX_NAME
        )
        or DEFAULT_INDEX_NAME,
        namespace=_read_setting(
            "PINECONE_NAMESPACE", secrets, DEFAULT_NAMESPACE
        )
        or DEFAULT_NAMESPACE,
        text_field=_read_setting(
            "PINECONE_TEXT_FIELD", secrets, DEFAULT_TEXT_FIELD
        )
        or DEFAULT_TEXT_FIELD,
    )
