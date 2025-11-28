from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable, Iterator, Optional


def read_text(path: str | Path, encoding: str = "utf-8") -> str:
    return Path(path).read_text(encoding=encoding)


def write_text(path: str | Path, text: str, encoding: str = "utf-8") -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding=encoding)


def read_json(path: str | Path, encoding: str = "utf-8") -> Any:
    return json.loads(read_text(path, encoding=encoding))


def write_json(path: str | Path, obj: Any, *, indent: int = 2) -> None:
    write_text(path, json.dumps(obj, indent=indent, ensure_ascii=False))


def iter_lines(path: str | Path, encoding: str = "utf-8") -> Iterator[str]:
    with Path(path).open("r", encoding=encoding) as f:
        for line in f:
            yield line.rstrip("\n")


def ensure_parent_dir(path: str | Path) -> Path:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    return p
