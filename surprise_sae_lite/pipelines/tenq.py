from __future__ import annotations

import logging
from dataclasses import dataclass
from pathlib import Path

from ..paths import ProjectPaths

log = logging.getLogger(__name__)


@dataclass
class TenQPipelineConfig:
    input_path: Path
    output_path: Path


def run(config: TenQPipelineConfig) -> None:
    """Process 10-Q (ten-q) filings into a model-ready format.

    Placeholder. Rename old 10q_*.py to tenq_*.py when importing.
    """
    log.info("10-Q pipeline starting")
    log.info("Input: %s", config.input_path)
    log.info("Output: %s", config.output_path)

    raise NotImplementedError(
        "Pipeline not implemented in this template. "
        "Move your existing 10q processing logic into surprise_sae_lite/pipelines/tenq.py::run"
    )


def main(input_path: str, output_path: str) -> int:
    paths = ProjectPaths.from_root()
    paths.ensure_dirs()

    cfg = TenQPipelineConfig(
        input_path=Path(input_path),
        output_path=Path(output_path),
    )
    run(cfg)
    return 0
