from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def repo_root() -> Path:
    """Resolve repo root by walking up until we find requirements.txt or .git."""
    here = Path(__file__).resolve()
    for parent in [here.parent, *here.parents]:
        if (parent / "requirements.txt").exists() or (parent / ".git").exists():
            return parent
    # Fallback: parent of package
    return here.parent.parent


@dataclass(frozen=True)
class ProjectPaths:
    root: Path
    data: Path
    outputs: Path
    raw: Path
    interim: Path
    processed: Path

    @staticmethod
    def from_root(root: Path | None = None) -> "ProjectPaths":
        r = root if root is not None else repo_root()
        data = r / "data"
        outputs = r / "outputs"
        return ProjectPaths(
            root=r,
            data=data,
            outputs=outputs,
            raw=data / "raw",
            interim=data / "interim",
            processed=data / "processed",
        )

    def ensure_dirs(self) -> None:
        for p in [self.data, self.outputs, self.raw, self.interim, self.processed]:
            os.makedirs(p, exist_ok=True)
