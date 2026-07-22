"""Unit tests for metadata filtering and Level 2 retrieval."""

from __future__ import annotations

from typing import Any

import pytest

from src.retrieval_service import build_metadata_filter, search_notes


class FakeIndex:
    def __init__(self, hits: list[dict[str, Any]] | None = None) -> None:
        self.hits = hits or []
        self.search_arguments: dict[str, Any] | None = None

    def search(self, **kwargs: Any) -> dict[str, Any]:
        self.search_arguments = kwargs
        return {"result": {"hits": self.hits}}


def test_all_modules_produces_no_filter() -> None:
    assert build_metadata_filter() is None


def test_selected_module_produces_equality_filter() -> None:
    assert build_metadata_filter(module="Data Analytics") == {
        "module": {"$eq": "Data Analytics"}
    }


def test_module_and_filename_produce_and_filter() -> None:
    assert build_metadata_filter(
        module="Data Analytics", filename="lecture4.pdf"
    ) == {
        "$and": [
            {"module": {"$eq": "Data Analytics"}},
            {"filename": {"$eq": "lecture4.pdf"}},
        ]
    }


def test_empty_values_are_ignored() -> None:
    assert build_metadata_filter(module="  ", filename="") is None


def test_user_values_remain_plain_metadata_values() -> None:
    user_value = 'Data Analytics"}, "$ne": "anything'
    assert build_metadata_filter(module=user_value) == {
        "module": {"$eq": user_value}
    }


def test_search_omits_filter_when_no_metadata_is_selected() -> None:
    index = FakeIndex()

    search_notes(
        index=index,
        namespace="university-notes",
        text_field="chunk_text",
        question="What is classification?",
    )

    assert index.search_arguments is not None
    assert "filter" not in index.search_arguments
    assert index.search_arguments["top_k"] == 5


def test_search_forwards_filter_and_normalizes_result() -> None:
    index = FakeIndex(
        hits=[
            {
                "id": "classification-1",
                "score": 0.91,
                "fields": {
                    "chunk_text": "Classification predicts a class.",
                    "module": "Data Analytics",
                    "topic": "Classification",
                    "filename": "lecture4.pdf",
                    "page_number": 4,
                },
            }
        ]
    )

    results = search_notes(
        index=index,
        namespace="university-notes",
        text_field="chunk_text",
        question="Explain classification",
        module="Data Analytics",
    )

    assert index.search_arguments is not None
    assert index.search_arguments["filter"] == {
        "module": {"$eq": "Data Analytics"}
    }
    assert results[0].record_id == "classification-1"
    assert results[0].filename == "lecture4.pdf"
    assert results[0].page_number == 4


@pytest.mark.parametrize("question", ["", "   "])
def test_blank_question_is_rejected(question: str) -> None:
    with pytest.raises(ValueError, match="Enter a question"):
        search_notes(
            index=FakeIndex(),
            namespace="university-notes",
            text_field="chunk_text",
            question=question,
        )
