"""Typed data models shared across the application."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class SearchResult:
    """A normalized lecture-note result returned by Pinecone."""

    record_id: str
    text: str
    score: float
    module: str = "Unknown"
    topic: str = "Note"
    filename: str | None = None
    page_number: int | None = None
