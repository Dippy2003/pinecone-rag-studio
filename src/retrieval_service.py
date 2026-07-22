"""Semantic retrieval and metadata-filter construction."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from src.models import SearchResult


RESULT_FIELDS = [
    "chunk_text",
    "module",
    "topic",
    "filename",
    "page_number",
]


def build_metadata_filter(
    module: str | None = None,
    filename: str | None = None,
) -> dict[str, Any] | None:
    """Build a Pinecone metadata filter from non-empty user selections."""

    conditions: list[dict[str, dict[str, str]]] = []

    normalized_module = module.strip() if module else ""
    normalized_filename = filename.strip() if filename else ""

    if normalized_module:
        conditions.append({"module": {"$eq": normalized_module}})
    if normalized_filename:
        conditions.append({"filename": {"$eq": normalized_filename}})

    if not conditions:
        return None
    if len(conditions) == 1:
        return conditions[0]
    return {"$and": conditions}


def _read_value(value: Any, key: str, default: Any = None) -> Any:
    if isinstance(value, Mapping):
        return value.get(key, default)
    return getattr(value, key, default)


def _normalize_page_number(value: Any) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def normalize_search_hit(hit: Any, text_field: str) -> SearchResult:
    """Convert a Pinecone result hit into a predictable application model."""

    fields = _read_value(hit, "fields", {}) or {}
    return SearchResult(
        record_id=str(
            _read_value(hit, "id", _read_value(hit, "_id", "unknown"))
        ),
        text=str(_read_value(fields, text_field, "")),
        score=float(_read_value(hit, "score", 0.0) or 0.0),
        module=str(_read_value(fields, "module", "Unknown")),
        topic=str(_read_value(fields, "topic", "Note")),
        filename=_read_value(fields, "filename"),
        page_number=_normalize_page_number(
            _read_value(fields, "page_number")
        ),
    )


def search_notes(
    index: Any,
    namespace: str,
    text_field: str,
    question: str,
    module: str | None = None,
    filename: str | None = None,
    top_k: int = 5,
) -> list[SearchResult]:
    """Search lecture notes, optionally restricting candidates by metadata."""

    normalized_question = question.strip()
    if not normalized_question:
        raise ValueError("Enter a question before searching.")
    if top_k <= 0:
        raise ValueError("The number of results must be greater than zero.")

    search_arguments: dict[str, Any] = {
        "namespace": namespace,
        "top_k": top_k,
        "inputs": {"text": normalized_question},
        "fields": RESULT_FIELDS,
    }
    metadata_filter = build_metadata_filter(module, filename)
    if metadata_filter is not None:
        search_arguments["filter"] = metadata_filter

    response = index.search(**search_arguments)
    result = _read_value(response, "result", {}) or {}
    hits = _read_value(result, "hits", []) or []
    return [normalize_search_hit(hit, text_field) for hit in hits]
