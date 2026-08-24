"""Regression tests for optional configuration sources."""

from __future__ import annotations

from collections.abc import Iterator, Mapping
from typing import Any

from src.config import _read_setting


class MissingSecrets(Mapping[str, Any]):
    """Behave like Streamlit's proxy when no secrets file exists."""

    def __getitem__(self, key: str) -> Any:
        raise RuntimeError("No secrets file")

    def __iter__(self) -> Iterator[str]:
        raise RuntimeError("No secrets file")

    def __len__(self) -> int:
        raise RuntimeError("No secrets file")

    def get(self, key: str, default: Any = None) -> Any:
        raise RuntimeError("No secrets file")


def test_missing_streamlit_secrets_uses_safe_default(
    monkeypatch: Any,
) -> None:
    monkeypatch.delenv("OPTIONAL_SETTING", raising=False)

    value = _read_setting(
        "OPTIONAL_SETTING",
        MissingSecrets(),
        default="safe-default",
    )

    assert value == "safe-default"
