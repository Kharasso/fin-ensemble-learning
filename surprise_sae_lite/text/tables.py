from __future__ import annotations

from typing import Iterable, Sequence


def linearize_table(rows: Sequence[Sequence[str]], *, row_sep: str = " | ", table_sep: str = "\n") -> str:
    """Turn a table (list of rows) into a compact text representation.

    Keeps it simple; tune separators as needed.
    """
    return table_sep.join(row_sep.join(str(cell) for cell in row) for row in rows)
