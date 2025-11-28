from __future__ import annotations

import re


_WS_RE = re.compile(r"\s+")
_CTRL_RE = re.compile(r"[\x00-\x08\x0B\x0C\x0E-\x1F]")


def clean_text(text: str) -> str:
    """Basic text cleaning suitable for research pipelines.

    - strips control chars
    - normalizes whitespace
    """
    text = _CTRL_RE.sub(" ", text)
    text = _WS_RE.sub(" ", text).strip()
    return text
